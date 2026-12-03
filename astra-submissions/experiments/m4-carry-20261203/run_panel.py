"""Run the frozen note-434 panel. Use the course kit's Python for audit.py."""
import argparse
import hashlib
import json
import os
import shlex
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


SEEDS = (638200, 638202, 638204, 638206)
CORES = ("4,5", "6,7")
FIXED = dict(MIST_SEARCH="m4", MIST_THREADS="1", MIST_PIECE_GUARD="0.10",
             ASTRA_SF_ALLCHILDREN="1", MIST_CAP="2000", MIST_SAMPLES="32",
             MIST_SF_WORKERS="2", MIST_M4_MIN_FRESH="16", MIST_M4_FIXED_ITERATIONS="40")


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("binary", "package", "kit", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    kit = args.kit.resolve()
    inputs = dict(binary=args.binary.resolve(), stockfish=args.package.resolve() / "bin/stockfish",
                  history=args.package.resolve() / "data/history.bin", referee=kit / "referee.py")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("MIST_", "ASTRA_", "FOW_"))}
    env.update(FIXED, MIST_STOCKFISH=str(inputs["stockfish"]), MIST_HISTORY_TABLE=str(inputs["history"]))
    wrapper = out / "seat.sh"
    wrapper.write_text('exec "$1" 2>"$2"\n')
    manifest = dict(files={k: dict(path=str(p), sha256=digest(p)) for k, p in inputs.items()},
                    fixed=FIXED, cores=CORES, seeds=SEEDS)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

    def play(name, white, black, seed, cores, plies):
        print(f"start {name} {white}/{black} on {cores}", flush=True)
        def command(arm, color, seat_seed):
            return shlex.join(["env", f"FOW_SEED={seat_seed}", f"MIST_M4_COLD_START={int(arm == 'cold')}",
                               f"MIST_M4_UNIFORM_FRESH={int(arm == 'uniform')}", "bash", str(wrapper),
                               str(inputs["binary"]), str(out / f"{name}-{color}.log")])
        path = out / f"{name}.json"
        started = time.monotonic()
        subprocess.run(["taskset", "-c", cores, str(kit / ".venv/bin/python"), str(inputs["referee"]),
                        "--trusted-local", "--white", command(white, "white", seed),
                        "--black", command(black, "black", seed + 1), "--id", name,
                        "--white-name", white, "--black-name", black, "--base-time", "180",
                        "--increment", "2", "--max-plies", str(plies), "--output", str(path)],
                       check=True, env=env, stdout=subprocess.DEVNULL)
        replay = json.loads(path.read_text())
        print(f"{name} {replay['result']} {replay['reason']} {len(replay['frames'])-1} plies "
              f"{time.monotonic()-started:.1f}s", flush=True)
        return replay

    smoke = play("preflight", "cold", "uniform", 638150, CORES[0], 6)
    if smoke["reason"] != "Move limit reached":
        raise RuntimeError("inspect preflight before playing the panel")
    for side, cold in (("white", 1), ("black", 0)):
        log = (out / f"preflight-{side}.log").read_text()
        if (log.count("mist: m4 ok=1") != 3 or log.count(" iters=40 ") != 3
                or "search m4 (evaluator stockfish workers)" not in log
                or f"M4 cold_start={cold} fixed_iterations=40" not in log
                or ("M4 fresh worlds sampled uniformly" in log) != (side == "black")):
            raise RuntimeError(f"inspect preflight {side} configuration or incomplete solve")

    def lane(index):
        for pair, seed in enumerate(SEEDS):
            for turn in range(2):
                arm = ("cold", "uniform")[(index + pair + turn) % 2]
                color = ("white", "black")[(index + pair) % 2]
                white, black = (arm, "warm") if color == "white" else ("warm", arm)
                play(f"p{pair}-{arm}-{color}", white, black, seed, CORES[index], 1000)

    with ThreadPoolExecutor(max_workers=2) as executor:
        list(executor.map(lane, (0, 1)))


if __name__ == "__main__":
    main()
