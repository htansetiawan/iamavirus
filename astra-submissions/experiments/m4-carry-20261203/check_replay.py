"""Check the replay adapter on live same-policy traces and historical off-policy prefixes."""
import argparse
import json
import os
import subprocess
from pathlib import Path

from run_panel import FIXED, digest


def fields(line):
    return dict(x.split("=", 1) for x in line.split() if "=" in x)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("panel", "binary", "bleeds", "controls", "output"):
        p.add_argument("--" + key, type=Path, required=True)
    args = p.parse_args()
    files = json.loads((args.panel / "manifest.json").read_text())["files"]
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ASTRA_", "FOW_", "MIST_"))}
    env.update(FIXED, MIST_STOCKFISH=files["stockfish"]["path"], MIST_HISTORY_TABLE=files["history"]["path"])
    rows = []
    def run(feed, forced, seed, warm):
        result = subprocess.run([args.binary], input=feed, text=True, capture_output=True, check=True,
                                env=dict(env, FOW_SEED=str(seed), MIST_FORCE_MOVES=forced,
                                         MIST_M4_REPLAY_PREFIX=str(int(warm))), timeout=180)
        moves = [s[5:] for s in result.stdout.splitlines() if s.startswith("move ")]
        lines = result.stderr.splitlines()
        markers = [i for i,s in enumerate(lines) if s.startswith("mist: replay prefix ")]
        prefix = forced.split(",") if forced else []
        assert moves[:-1] == prefix and len(markers) == (len(prefix) if warm else 0)
        target = lines[markers[-1]+1:] if markers else lines
        log = [fields(s) for s in target if s.startswith("mist: m4 ok=")]
        assert len(log) == 1 and log[0]["ok"] == "1" and log[0]["over"] == "0"
        assert any(" iters=40 " in s for s in target)
        props = [fields(lines[i]) for i in markers]
        return dict(move=moves[-1], carry=int(log[0]["carry"]), groups=int(log[0]["groups"]),
                    offI=int(log[0]["offI"]), prefix_divergences=sum(x["proposed"] != x["actual"] for x in props))

    # Each warm seat saw a different opponent in the panel, and both colours are represented.
    for basename, side in (("p0-cold-white", "black"), ("p0-uniform-black", "white")):
        replay = json.loads((args.panel / (basename + ".json")).read_text())
        frames = replay["frames"]
        ix = int(side == "black")
        k = 6
        ply = 2*(k-1)+ix
        assert replay[side] == "warm" and len(frames) > ply+1
        feed = ["fow", f"{side[0]} 180 2"]
        for j, f in enumerate(frames[:ply+1]):
            feed.append(f[side])
            if j % 2 == ix:
                feed.append(str(f["clocks"][ix]))
        forced = ",".join(frames[j+1]["move"] for j in range(ix, ply, 2))
        feed = "\n".join(feed)+"\n"
        pair = [run(feed, forced, 638200+ix, w) for w in (False, True)]
        real = [fields(s) for s in (args.panel / f"{basename}-{side}.log").read_text().splitlines()
                if s.startswith("mist: m4 ok=") and fields(s)["ply"] == str(ply)][0]
        assert pair[0]["carry"] == 0 and pair[1]["carry"] == int(real["carry"]) > 0
        assert pair[1]["move"] == frames[ply+1]["move"] and pair[1]["groups"] == int(real["groups"])
        rows.append(dict(source=basename, side=side, ply=ply, cold=pair[0], warm=pair[1],
                         observed=frames[ply+1]["move"], live_groups=int(real["groups"])))
    for suite in (args.bleeds, args.controls):
        entries = json.loads(suite.read_text())
        for side in ("white", "black"):
            # Frozen slice for protocol coverage. No selection on move, outcome, or search.
            cohort = [e for e in entries if e["side"] == side and 6 <= e["k"] <= 12
                      and (suite != args.controls or e["kind"] == "control")]
            for e in sorted(cohort, key=lambda e: (e["game"], e["k"]))[:2]:
                pair = [run(e["feed"], e["forced"], 1, w) for w in (False, True)]
                assert pair[0]["carry"] == 0
                rows.append(dict(source=suite.name, game=e["game"], side=side, ply=e["ply"],
                                 cold=pair[0], warm=pair[1], observed=e["played"]))
    assert len(rows) == 10
    args.output.write_text(json.dumps(dict(binary=digest(args.binary), rows=rows), indent=2) + "\n")
    print(f"{len(rows)} paired traces, {sum(r['warm']['carry'] > 0 for r in rows)} warm targets with carry")


if __name__ == "__main__":
    main()
