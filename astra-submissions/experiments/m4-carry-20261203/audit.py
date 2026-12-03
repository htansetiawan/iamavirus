"""Recompute all frames and endings with the course referee, then join exact decision plies."""
import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

from run_panel import SEEDS, digest


def keyvals(line):
    return dict(field.split("=", 1) for field in line.split() if "=" in field)


def check_game(ref, directory, pair, arm, color):
    name = f"p{pair}-{arm}-{color}"
    replay = json.loads((directory / f"{name}.json").read_text())
    frames = replay["frames"]
    issues = []
    def check(ok, message):
        if not ok:
            issues.append(message)

    check(replay[color] == arm and {replay["white"], replay["black"]} == {arm, "warm"}, "seats")
    board = ref.FowBoard()
    repetitions = Counter({ref.position_key(board): 1})
    for ply, frame in enumerate(frames):
        if ply:
            assert ref.outcome(board, repetitions) is None
            move = ref.chess.Move.from_uci(frame["move"])
            assert move in ref.fow_moves(board), (name, ply)
            board.push(move)
            repetitions[ref.position_key(board)] += 1
        assert ref.make_frame(board, frame["clocks"], frame["move"]) == frame, (name, ply)
    check(ref.outcome(board, repetitions) == (replay["result"], replay["reason"]), "termination")
    check(not replay.get("studentReports") and not replay.get("failedSide"), "referee failure")
    check(replay["timeControl"] == {"baseSeconds": 180, "incrementSeconds": 2}, "clock configuration")
    seats = {}
    for ix, side in enumerate(("white", "black")):
        role = replay[side]
        text = (directory / f"{name}-{side}.log").read_text()
        check("stockfish ready" in text and "search m4 (evaluator stockfish workers)" in text, f"{side} evaluator")
        check(f"M4 cold_start={int(role == 'cold')} fixed_iterations=40" in text
              and ("M4 fresh worlds sampled uniformly" in text) == (role == "uniform"), f"{side} settings")
        lines = [keyvals(line) for line in text.splitlines() if line.startswith("mist: n=")]
        solves = [keyvals(line) for line in text.splitlines() if line.startswith("mist: m4 ok=")]
        by_ply = {int(s["ply"]): s for s in solves}
        own_plies = list(range(ix, len(frames)-1, 2))
        check(len(by_ply) == len(solves) and set(by_ply) <= set(own_plies), f"{side} search alignment")
        check(len(lines) == len(own_plies), f"{side} decision count")
        check("lost the protocol phase" not in text and "no belief, decided" not in text
              and "not legal on every board" not in text, f"{side} fallback")
        turns = []
        for row, ply in zip(lines, own_plies):
            s = by_ply.get(ply)
            check(row["move"] == frames[ply+1]["move"] and int(row["n"]) == len(turns)+1, f"{side} move {ply}")
            belief = re.fullmatch(r"(\d+)(\(capped\))?", row["|P|"])
            t = dict(ply=ply, boards=int(belief[1]), overflow=bool(belief[2]), move=row["move"],
                     iters=int(row["iters"]), nodes=int(row["nodes"]))
            if s:
                for k in ("carry", "offI", "fresh", "groups", "expand", "fallback", "scored"):
                    t[k] = int(s[k])
                t["time_fraction"] = round(float(s["total"]) / float(s["budget"]), 4)
                check(s["ok"] == s["snapshot"] == "1" and s["over"] == "0" and t["iters"] == 40,
                      f"{side} unfinished solve {ply}")
                if role == "cold":
                    check(t["carry"] == t["offI"] == 0, f"{side} cold carry {ply}")
            else:
                check(int(row["moves"]) == 1 and t["iters"] == 0, f"{side} missing search {ply}")
            turns.append(t)
        half = slice(32, 64) if ix == 0 else slice(0, 32)
        view6 = frames[own_plies[5]][side][half] if len(own_plies) >= 6 else ""
        seats[side] = dict(role=role, opening=[d["move"] for d in turns[:8]],
                           visible6=32-view6.count("?") if view6 else None, turns=turns)
    score = {"1-0": 1.0, "1/2-1/2": .5, "0-1": 0.0}.get(replay["result"])
    if score is not None and color == "black":
        score = 1-score
    return dict(game=name, seed=SEEDS[pair], pair=pair, arm=arm, color=color, score=score,
                result=replay["result"], reason=replay["reason"], plies=len(frames)-1, issues=issues, seats=seats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest = json.loads((args.run / "manifest.json").read_text())
    for item in manifest["files"].values():
        assert digest(Path(item["path"])) == item["sha256"], item
    sys.path.insert(0, str(Path(manifest["files"]["referee"]["path"]).parent))
    import referee
    games = [check_game(referee, args.run, p, a, c) for p in range(len(SEEDS))
             for a in ("cold", "uniform") for c in ("white", "black")]
    summary = {}
    for arm in ("cold", "uniform"):
        rows = [g for g in games if g["arm"] == arm]
        color_scores = {c: sum(g["score"] for g in rows if g["color"] == c) for c in ("white", "black")}
        pairs = [sum(g["score"] for g in rows if g["pair"] == p) for p in range(len(SEEDS))]
        passed = sum(pairs) >= 6 and sum(x > 1 for x in pairs) >= 3 and not any(g["issues"] for g in rows)
        summary[arm] = dict(scores_by_color=color_scores, pair_scores=pairs, followup_trigger=passed,
                            wdl=[sum(g["score"] == s for g in rows) for s in (1, .5, 0)])
    diagnostics = {}
    for role in ("cold", "uniform", "warm"):
        seats = [s for g in games for s in g["seats"].values() if s["role"] == role]
        turns = [t for s in seats for t in s["turns"]]
        solves = [t for t in turns if "carry" in t]
        black = [g["seats"]["black"]["visible6"] for g in games if g["seats"]["black"]["role"] == role]
        diagnostics[role] = dict(decisions=len(turns), searches=len(solves),
                                 carried=sum(t["carry"] > 0 for t in solves),
                                 overflow=sum(t["overflow"] for t in turns),
                                 max_groups=max(t["groups"] for t in solves),
                                 max_time_fraction=max(t["time_fraction"] for t in solves),
                                 black_visible6=black,
                                 black_visible6_median=statistics.median(n for n in black if n is not None))
    args.output.write_text(json.dumps(dict(manifest=manifest, summary=summary, diagnostics=diagnostics,
                                           games=games), separators=(",", ":")) + "\n")
    print(json.dumps(dict(summary=summary, diagnostics=diagnostics, issues=[(g["game"], g["issues"])
                         for g in games if g["issues"]]), indent=2))


if __name__ == "__main__":
    main()
