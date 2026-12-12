"""Check the native opening hash and all supported keys. No Stockfish is needed."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import subprocess

from book import SIDES, TEACHER, examples, fit, generate, load

HERE = Path(__file__).resolve().parent


def run(bot, game, side, ply, seed=2, enabled=True):
    color = SIDES[side]
    frames = game['frames']
    lines = ['fow', f'{color[0]} 180 2']
    for i, f in enumerate(frames[:ply+1]):
        lines.append(f[color])
        if i % 2 == side:
            lines.append('180')
    played = [f['move'] for f in frames[side+1:ply+1:2]]
    env = dict(PATH=os.environ['PATH'], FOW_SEED=str(seed),
               MIST_MAX_SECONDS='0.03', MIST_FORCE_MOVES=','.join(played),
               MIST_HISTORY_TABLE=str(bot / 'data/history.bin'),
               MIST_PIECE_GUARD='0.10', ASTRA_OPENING=str(int(enabled)))
    result = subprocess.run([bot/'mist'], input='\n'.join(lines)+'\n',
                            text=True, capture_output=True, env=env, timeout=10, check=True)
    out = result.stdout.splitlines()
    assert out[:-1] == ['ready']+['move '+m for m in played], (out, played)
    assert out[-1].startswith('move ') and 'is not legal' not in result.stderr
    key = re.search(r'astra: opening ([a-f0-9]+) ', result.stderr)
    return (int(key[1], 16) if key else None), out[-1].split()[1], result.stderr


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bot', type=Path)
    p.add_argument('replays')
    args = p.parse_args()
    bot = args.bot.resolve()
    games = list(load([args.replays]))
    table, ids = fit(games)
    assert ids == (HERE/'train-ids.txt').read_text().splitlines()
    assert generate(table) == (bot/'src/openings.inc').read_text()
    cases = {}
    for game in games:
        if game['id'] not in ids:
            continue
        for side, color in enumerate(SIDES):
            if game[color] != TEACHER:
                continue
            for key, _, ply in examples(game,side):
                if key in table:
                    cases.setdefault(key, (game, side, ply))
    counts = Counter()
    for key, case in cases.items():
        got, move, err = run(bot, *case)
        if got is None:
            assert 'samples=0' not in err, err
            counts['guard_or_search'] += 1
        else:
            assert key == got and move in table[key], (case[0]['id'], hex(key), got, move)
            counts['native_key'] += 1
    assert counts['native_key'] >= len(table)-2
    first = next(case for case in cases.values() if case[2]==1)
    assert run(bot, *first, enabled=False)[0] is None
    assert {run(bot, *first, seed=n)[1] for n in [1,2]} == {'c7c6','g8f6'}
    # At decision five the actual search should run and reject the two exposed pawn takes.
    example = next(g for g in games if g['id']=='jjo4av71')
    key, move, err = run(bot, example, 1, 9)
    assert key is None and 'recapture left out 2' in err
    assert move not in ('c6d5','e6d5')
    print(json.dumps(dict(counts, keys=len(table), split_seed=True, ablation=True,
                          exposed_pawn_takes_removed=2, fallback=move), indent=2))


if __name__ == '__main__':
    main()
