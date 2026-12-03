"""Join full-clock Black search timings to the exact played moves and Fable's material labels."""
import argparse
import json
import statistics
import sys
from collections import Counter
from pathlib import Path


def fields(line):
    return dict(x.split("=", 1) for x in line.split() if "=" in x)


def promotion_replies(ref, frames, ply):
    """Hindsight only. Enumerate one Black move, a White promotion, and a possible immediate retake."""
    board = ref.FowBoard()
    visits = Counter({ref.position_key(board): 1})
    for frame in frames[1:ply+1]:
        board.push(ref.chess.Move.from_uci(frame["move"]))
        visits[ref.position_key(board)] += 1

    def after(position, counts, move):
        child = position.copy(stack=False)
        child.push(move)
        seen = counts.copy()
        seen[ref.position_key(child)] += 1
        end = ref.outcome(child, seen)
        return child, seen, end[0] if end else None

    safe = 0
    prevent, answer = [], []
    for black in ref.fow_moves(board):
        white_turn, wv, end = after(board, visits, black)
        if end == "1-0":
            continue
        safe += 1
        exposed, lasting = False, False
        for promo in ref.fow_moves(white_turn) if end is None else ():
            if not promo.promotion:
                continue
            black_turn, bv, result = after(white_turn, wv, promo)
            if result in ("0-1", "1/2-1/2"):
                continue
            exposed = True
            if result == "1-0" or not any(
                after(black_turn, bv, retake)[2] != "1-0"
                for retake in ref.fow_moves(black_turn) if retake.to_square == promo.to_square
            ):
                lasting = True
                break
        if not exposed:
            prevent.append(black.uci())
        if not lasting:
            answer.append(black.uci())
    return dict(king_safe_moves=safe, prevent_safe_promotion=prevent, prevent_or_immediately_retake=answer)


def summarize(rows):
    if not rows:
        return {"decisions": 0}
    def median(key):
        return round(statistics.median(r[key] for r in rows), 3)
    return dict(decisions=len(rows), games=len({r["game"] for r in rows}),
                median_setup_seconds=median("setup_seconds"), median_setup_fraction=median("setup_fraction"),
                max_setup_fraction=max(r["setup_fraction"] for r in rows),
                median_iterations=median("iterations"), min_iterations=min(r["iterations"] for r in rows),
                median_expansions=median("expansions"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replays", type=Path)
    parser.add_argument("shape", type=Path, help="Fable's local_shape.json, used only for the first material event")
    parser.add_argument("output", type=Path)
    parser.add_argument("--kit", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.kit.resolve()))
    import referee as ref
    labels = {r["file"]: r for r in json.loads(args.shape.read_text())["rows"] if r["role"] == "A:v41b"}
    games, rows = [], []
    for path in sorted(args.replays.glob("p*-a-black.json")):
        game = json.loads(path.read_text())
        assert game["black"] == "iamavirus-v41b" and game["white"] == "v38-review"
        frames = game["frames"]
        total = (len(frames)-1)//2
        log = game["privateDiagnostics"]["black"].splitlines()
        searches = {int(f["ply"]):f for line in log if line.startswith("mist: m4 ok=")
                    for f in [fields(line)]}
        choices = {2*int(f["n"])-1:f for line in log if line.startswith("mist: n=") for f in [fields(line)]}
        label = labels[path.name]
        first = label["fb"]["d"] if label["fb"] else None
        games.append(dict(game=path.stem, black_decisions=total, first_material_loss_ply=first,
                          result=game["result"], matched=len(searches.keys() & choices.keys())))
        for ply in sorted(searches.keys() & choices.keys()):
            solve, choice = searches[ply], choices[ply]
            assert ply % 2 and 0 < ply < len(frames)-1
            assert choice["move"] == frames[ply+1]["move"] and solve["ok"] == "1"
            setup, budget = float(solve["setup"]), float(solve["budget"])
            assert budget > 0 and int(solve["over"]) == 0
            rows.append(dict(game=path.stem, ply=ply, decision=int(choice["n"]), move=choice["move"],
                             groups=int(solve["groups"]), setup_seconds=setup, budget_seconds=budget,
                             setup_fraction=round(setup/budget, 6), solve_seconds=float(solve["solve"]),
                             iterations=int(choice["iters"]), expansions=int(solve["expand"]),
                             first_material_loss=(ply==first)))
            if ply == first:
                reply = frames[ply+2]["move"]
                rows[-1].update(reply=reply, reply_started_hidden=frames[ply]["black"][ref.chess.parse_square(reply[:2])] == "?",
                                material_swing=label["fb"]["swing"])
                if ref.chess.Move.from_uci(reply).promotion:
                    rows[-1]["promotion_probe"] = promotion_replies(ref, frames, ply)
    assert len(games) == 10 and len(rows) == sum(g["matched"] for g in games)
    high = [r for r in rows if r["groups"] > 1024]
    low = [r for r in rows if r["groups"] <= 1024]
    losses = [r for r in rows if r["first_material_loss"]]
    result = dict(games=games, threshold=1024, possible_decisions=sum(g["black_decisions"] for g in games),
                  all=summarize(rows), high=summarize(high), low=summarize(low),
                  material_loss=summarize(losses),
                  material_events_total=sum(g["first_material_loss_ply"] is not None for g in games),
                  material_events_high=sum(r["groups"]>1024 for r in losses),
                  largest=max(rows, key=lambda r:r["groups"]), rows=rows)
    args.output.write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("games", "rows")},indent=2))


if __name__ == "__main__":
    main()
