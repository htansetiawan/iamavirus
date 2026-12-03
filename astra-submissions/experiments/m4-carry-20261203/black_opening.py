"""Matched Black opening intervention requested in review 435, measured through ply 16."""
import argparse
import json
import os
import shlex
import statistics
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run_panel import CORES, digest


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("black", "white", "out", "kit", "report"):
        ap.add_argument("--"+k, type=Path, required=True)
    ap.add_argument("--audit-only", action="store_true", help="Read existing replays and full seat logs.")
    args = ap.parse_args()
    out = args.out.resolve()
    if not args.audit_only:
        out.mkdir(parents=True, exist_ok=False)
    white = args.white.resolve()  # official v41a build directory
    black = args.black.resolve()
    kit = args.kit.resolve()
    files = [black, white/"mist", white/"bin/stockfish", white/"data/history.bin", kit/"referee.py"]
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ASTRA_", "FOW_", "MIST_"))}
    env.update(MIST_STOCKFISH=str(files[2]), MIST_HISTORY_TABLE=str(files[3]), ASTRA_SF_ALLCHILDREN="1",
               MIST_PIECE_GUARD="0.10", MIST_MAX_SECONDS="1", MIST_CAP="200000", MIST_SF_WORKERS="2")
    wrapper = out/"seat.sh"
    if not args.audit_only:
        wrapper.write_text('exec "$1" 2>"$2"\n')
    seeds = (638310, 638312, 638314, 638316)

    def play(pair, n):
        seed = seeds[pair]
        name = f"p{pair}-gt{n}"
        path = out / (name+".json")
        def command(side, exe, variables):
            return shlex.join(["env", *variables, "bash", str(wrapper), str(exe), str(out/f"{name}-{side}.log")])
        if not args.audit_only:
            subprocess.run(["taskset", "-c", CORES[pair%2], str(kit/".venv/bin/python"), str(files[-1]),
                            "--trusted-local", "--white", command("white", files[1], [f"FOW_SEED={seed}"]),
                            "--black", command("black", black, [f"FOW_SEED={seed+1}", "MIST_SEARCH=m4",
                                                                f"MIST_M4_BLACK_OPENING_GT={n}"]),
                            "--white-name", "v41a", "--black-name", f"gt{n}", "--id", name,
                            "--base-time", "180", "--increment", "2", "--max-plies", "16",
                            "--output", str(path)], env=env, check=True, stdout=subprocess.DEVNULL)
        game = json.loads(path.read_text())
        frames = game["frames"]
        log = (out/f"{name}-black.log").read_text()
        def fields(line):
            return dict(s.split("=",1) for s in line.split() if "=" in s)
        decisions = [fields(l) for l in log.splitlines() if l.startswith("mist: n=")]
        solves = [fields(l) for l in log.splitlines() if l.startswith("mist: m4 ok=")]
        called = [int(l.split("=")[-1]) for l in log.splitlines() if l.startswith("mist: black opening GT")]
        assert called == list(range(1, min(n, len(decisions))+1))
        assert len(decisions) == (len(frames)-1)//2
        assert [d["move"] for d in decisions] == [f["move"] for f in frames[2::2]]
        assert "stockfish ready" in log and "search m4 (evaluator stockfish workers)" in log
        assert all(int(s["ply"]) >= 2*n+1 for s in solves)
        assert not game.get("failedSide") and not game.get("studentReports")
        by_ply = {int(s["ply"]): s for s in solves}
        turns = []
        for idx,d in enumerate(decisions):
            ply = 2*idx+1
            s = by_ply.get(ply)
            turns.append(dict(decision=idx+1, move=d["move"], belief=d["|P|"],
                              visible=32-frames[ply]["black"][:32].count("?"), iters=int(d["iters"]),
                              groups=int(s["groups"]) if s else None, carry=int(s["carry"]) if s else None,
                              ok=int(s["ok"]) if s else None, over=int(s["over"]) if s else None))
        result = dict(seed=seed, gt=n, plies=len(frames)-1, reason=game["reason"], result=game["result"],
                      turns=turns, vision6=turns[5]["visible"] if len(turns)>=6 else None)
        print(name, result["reason"], "vision6", result["vision6"], flush=True)
        return result

    def lane(i):
        rows = []
        for pair in range(i,len(seeds),2):
            for n in ((0,4) if pair in (0,3) else (4,0)):
                rows.append(play(pair,n))
        return rows
    with ThreadPoolExecutor(2) as workers:
        rows = [r for lane_rows in workers.map(lane,(0,1)) for r in lane_rows]
    rows.sort(key=lambda r:(r["seed"],r["gt"]))
    diffs = [b["vision6"]-a["vision6"] if a["vision6"] is not None and b["vision6"] is not None else None
             for a,b in zip(rows[::2],rows[1::2])]
    valid = [x for x in diffs if x is not None]
    issues = []
    for row in rows:
        for turn in row["turns"]:
            symptoms = []
            if turn["ok"] == 0:
                symptoms.append("M4 returned failure")
            if turn["ok"] == 1 and turn["iters"] == 0:
                symptoms.append("M4 returned success with zero iterations")
            if turn["over"] == 1:
                symptoms.append("M4 exceeded its time budget")
            if symptoms:
                issues.append(dict(seed=row["seed"], gt=row["gt"], decision=turn["decision"], symptoms=symptoms))
    passed = len(valid)==4 and statistics.median(valid)>=3 and sum(x>0 for x in valid)>=3 and not issues
    report=dict(files={str(p):digest(p) for p in files}, rows=rows, differences=diffs,
                solver_issues=issues, followup_trigger=passed)
    args.report.write_text(json.dumps(report, indent=2)+"\n")
    print("paired differences", diffs, "threshold reached", passed)


if __name__ == "__main__":
    main()
