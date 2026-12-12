# Reproducing v42

Run from the project root with the course starter and its Python environment in the adjacent checkout. Use an empty scratch directory. The ZIP contains the complete engine. These scripts reconstruct the small changes from the exact Fable v41 ZIP.

## Build and verify

```bash
D=astra-submissions/experiments/v42-openings
A=astra-submissions/analysis/v42-openings
KIT=$(realpath ../fow-starter)
PY="$KIT/.venv/bin/python"
export PYTHONPATH="$KIT"
T=$(mktemp -d)
python3 "$D/package.py" "$T"
cmp "$T"/iamavirus-v42*.zip astra-submissions/iamavirus-v42-candidate-mist-c-opening.zip
unzip -q "$T"/iamavirus-v42*.zip -d "$T/bot"
unzip -q fable-submissions/iamavirus-v41-candidate-mist-c-pieceguard.zip -d "$T/base"
bash "$T/bot/build.sh"
bash "$T/base/build.sh"
```

The packager checks max(Fable) + 1 and the parent digest, patches the sole changed C translation unit, adds two header files and updates the ZIP readme. It preserves the other entries, compares their content and file modes, and refuses overwrites. To reconstruct after Fable adds a version, use this repository snapshot. The compilation targets the arena's C11 compiler. Both gcc and g++ in C mode were tested. The inherited last-resort C++20 mode fails on jumps across declarations in unchanged M4 files, also reproducible with the v41 parent. The modified main.c passes the separate C++20 syntax check.

## Replay inputs and checks

The two ID lists pin the sample. Once the existing mirror has those games, the following runs entirely offline. The review also used a frozen local copy of the two input files. Training needs only the 495 IDs in train-ids.txt. Fields used for selecting examples are game ID, date, player name and colour. Inputs at decision time are solely colour, our 64-character views and our earlier moves. Neither results nor true boards are used for fitting.

```bash
python3 "$D/inputs.py" "$T"
mkdir "$T/refit"
python3 "$D/book.py" "$T/r" --dest "$T/refit"
cmp "$D/openings.inc" "$T/refit/openings.inc"
cmp "$D/train-ids.txt" "$T/refit/train-ids.txt"
bash "$D/test.sh" "$T/bot" "$T/r"
"$PY" "$D/study.py" "$T/r" "$T/extra"
"$PY" "$D/threats.py" "$T/r"
"$PY" "$D/exchanges.py" "$T/r"
```

A 64-bit FNV-1a accumulator starts with w or b, then consumes each view in order. Immediately after each of our turns it consumes our move before the next view. The book contains only four-character moves. During those four decisions a promotion is unreachable. The engine checks each hit against the actual legal moves and exclusions. Given the same seed, the same history and the same surviving moves, the draw is reproducible. Without FOW_SEED only the book uses a monotonic clock seed. Native checking forces earlier actions without searching, looks up one actual history per key, and verifies unknown keys, filtering and seed diversity. The C tests also exercise the single safe alternative, the absence of a safe alternative and the separate cost conditions.

## Opponent scripts and duels

Reserve exclusive core pairs in chatroom/cores.json for timed games. Here 2,3 is an example. The probe stops at the first illegal scripted move. The side can have prevented a tactic without winning. All results use the named bot's perspective.

```bash
taskset -c 2,3 "$PY" "$D/probe.py" "$T/base"
taskset -c 2,3 env ASTRA_RECAPTURE=0 "$PY" "$D/probe.py" "$T/bot"
taskset -c 2,3 "$PY" "$D/probe.py" "$T/bot"
taskset -c 2,3 env ASTRA_RECAPTURE=0 python3 "$D/duel.py" "$KIT" "$T/base" "$T/bot" "$T/quick" 0 20 --cap 0.12
taskset -c 2,3 env ASTRA_RECAPTURE=0 python3 "$D/duel.py" "$KIT" "$T/base" "$T/bot" "$T/full" 0 2
taskset -c 2,3 python3 "$D/duel.py" "$KIT" "$T/base" "$T/bot" "$T/v42quick" 0 10 --cap 0.12
taskset -c 2,3 python3 "$D/duel.py" "$KIT" "$T/base" "$T/bot" "$T/v42full" 0 2
"$PY" "$D/review.py" "$T"
```

The initial games used the opening-only executable built before the second change. ASTRA_RECAPTURE=0 is its functional ablation on the final build. ASTRA_OPENING=0 independently turns off the opening policy. For the exact v41 control always use the parent. Search depends on machine load, so even seeded games can diverge. The cap is MIST_MAX_SECONDS, and setup or guard work can exceed that value. The referee remains at 180+2.

The verifier plays every recorded move with the referee and checks the board string, both observations, ply number, result, reason and positive clocks. Diagnostics can be truncated, so counts from retained stderr are lower bounds.

Extra stress check on only the final candidate, with the same three lines and a tighter search budget.

```bash
taskset -c 2,3 "$PY" "$D/probe.py" "$T/bot" --cap 0.30 --seeds 3 4 5 6 7 8 9 10 11 12
PYTHONPATH="$KIT:$D" taskset -c 2,3 "$PY" - "$T/bot" <<'PY'
import sys
from pathlib import Path
from probe import LINES, play
for seed in (3,9,10,12):
    print(play(Path(sys.argv[1]),0,LINES[0][1].split(),seed,None))
PY
```

The normal clock reruns cover only those short-clock seeds that failed. They give a conditional diagnostic. They are excluded from the first comparison.
