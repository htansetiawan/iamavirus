#!/usr/bin/env python3
"""Adapter for Fable's run2.py --mist. ASTRA_REPLAY_BINARY selects the patched binary."""
import os
import subprocess
import sys


def main():
    binary = os.environ["ASTRA_REPLAY_BINARY"]
    forced = os.environ["MIST_FORCE_MOVES"]
    expected = len(forced.split(",")) if forced else 0
    env = dict(os.environ, MIST_SEARCH="m4", MIST_M4_REPLAY_PREFIX="1")
    # Forward the protocol as it runs. Keep only the target turn's diagnostics
    # so run2 cannot attribute a preceding guard, search, or truth probe to it.
    with subprocess.Popen([binary], env=env, stderr=subprocess.PIPE, text=True) as bot:
        tail = []
        prefixes = searches = carried = 0
        for line in bot.stderr:
            if line.startswith("mist: replay prefix "):
                prefixes += 1
                for earlier in tail:
                    if earlier.startswith("mist: m4 ok=1 "):
                        searches += 1
                        carried += int(earlier.split(" carry=")[1].split()[0]) > 0
                tail.clear()
            else:
                tail.append(line)
        sys.stderr.writelines(tail)
        print(f"warm replay: prefix={prefixes}/{expected} searches={searches} carried={carried}", file=sys.stderr)
        return bot.wait() or int(prefixes != expected)


if __name__ == "__main__":
    sys.exit(main())
