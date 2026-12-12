"""Play an extracted candidate against its extracted parent via the MIT referee."""
import argparse
import json
import shlex
import subprocess
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('kit', type=Path)
p.add_argument('base', type=Path)
p.add_argument('candidate', type=Path)
p.add_argument('dest', type=Path)
p.add_argument('start', type=int)
p.add_argument('stop', type=int)
p.add_argument('--cap', type=float)
args = p.parse_args()
kit = args.kit.resolve()
args.dest.mkdir(exist_ok=True, parents=True)
for game in range(args.start, args.stop):
    player = game % 2
    seed = 2 + game//2
    commands = []
    for color in range(2):
        env = ['env', f'FOW_SEED={seed}']
        if args.cap is not None:
            env.append(f'MIST_MAX_SECONDS={args.cap}')
        path = args.candidate if color == player else args.base
        commands.append(shlex.join(env + ['bash', str(path.resolve() / 'run.sh')]))
    path = args.dest / f'{game:03d}.json'
    if path.exists():
        raise FileExistsError(path)
    run = subprocess.run([kit/'.venv/bin/python', kit/'referee.py', '--trusted-local',
                          '--white', commands[0], '--black', commands[1],
                          '--base-time', '180', '--increment', '2', '--output', path],
                         capture_output=True, text=True, timeout=1500)
    if run.returncode:
        raise RuntimeError((run.stderr + run.stdout)[-800:])
    g = json.loads(path.read_text())
    value = {'1-0':1, '0-1':0, '1/2-1/2':0.5}[g['result']]
    print(game, seed, 'WB'[player], value if not player else 1-value,
          g['reason'], len(g['frames'])-1,
          ' '.join(f['move'] for f in g['frames'][1:9]), flush=True)
    if g.get('studentReports') or g.get('reports'):
        raise RuntimeError('check referee diagnostics')
