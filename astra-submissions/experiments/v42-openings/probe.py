"""Play a short, fixed adversarial script, stopping if its next action is illegal."""
import argparse
import json
import os
import select
import subprocess
import tempfile
import time
from collections import Counter
from pathlib import Path

import referee as r

# Actual opponent moves from the public archive. A scripted test is not a win.
LINES = [(0, 'c7c6 d8a5 f7f5 f5e4'), (1, 'd2d4 c2c3 d1a4'),
         (1, 'd2d4 c2c4 d1b3 b3e3 c4d5')]


def response(bot):
    if not select.select([bot.stdout], [], [], 18)[0]:
        raise TimeoutError('response')
    msg = bot.stdout.readline().strip()
    if not msg:
        raise RuntimeError('bot closed')
    return msg


def play(path, side, script, seed, cap):
    color = 'wb'[side]
    b = r.FowBoard()
    rep = Counter({r.position_key(b):1})
    clocks = 180.
    moves = []
    end = 'survived'
    env = dict(os.environ, FOW_SEED=str(seed))
    if cap:
        env['MIST_MAX_SECONDS'] = str(cap)
    with tempfile.TemporaryFile(mode='w+') as log, subprocess.Popen(
            ['bash', str(path / 'run.sh')], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=log, env=env, text=True) as bot:
        print('fow', color + ' 180 2', sep='\n', file=bot.stdin, flush=True)
        assert response(bot) == 'ready'
        for ply in range(2*len(script)+1-side):
            started = time.monotonic()
            print(r.observation(b, side == 0), file=bot.stdin, flush=True)
            if ply%2 == side:
                print(clocks, file=bot.stdin, flush=True)
                tag, u = response(bot).split()
                assert tag == 'move'
                clocks += 2 - (time.monotonic()-started)
            else:
                u = script[ply//2]
                if u not in [m.uci() for m in r.fow_moves(b)]:
                    end = 'script unavailable'
                    break
            b.push_uci(u)
            moves.append(u)
            rep[r.position_key(b)] += 1
            status = r.outcome(b, rep)
            if status:
                end = 'lost' if status[0] == ['0-1','1-0'][side] else status[0]
                break
        bot.stdin.close()
        assert bot.wait(timeout=10) == 0
        log.seek(0)
        err = log.read()
        assert 'stockfish ready' in err and 'is not legal' not in err
    return dict(color=color, seed=seed, script=script, moves=moves, status=end,
                book=err.count('astra: opening'), clock=round(clocks,3))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bot', type=Path)
    p.add_argument('--seeds', nargs='+', type=int, default=[1,2])
    p.add_argument('--cap', type=float)
    args = p.parse_args()
    for s, line in LINES:
        for seed in args.seeds:
            print(json.dumps(play(args.bot, s, line.split(), seed, args.cap)), flush=True)
