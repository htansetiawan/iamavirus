"""Reassemble the dated study from the project mirror, offline."""
import argparse
import json
from pathlib import Path
import re

here = Path(__file__).resolve().parent
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('dest', type=Path)
cli.add_argument('--raw', type=Path, default=here.parents[2] / 'data/raw/games')
args = cli.parse_args()
args.dest.mkdir(parents=True,exist_ok=True)
for name, filename in [('archive','r'), ('fresh','extra')]:
    ids = (here.parents[1]/'analysis/v42-openings'/f'{name}-ids.txt').read_text().splitlines()
    assert len(ids) == len(set(ids)) and all(re.fullmatch('[a-z0-9]{8}',k) for k in ids)
    paths = [args.raw/k/'replay.json' for k in ids]
    missing = [path for path in paths if not path.exists()]
    if missing:
        raise FileNotFoundError(f'{len(missing)} replays missing. First is {missing[0]}')
    with open(args.dest/filename,'x') as out:
        for key,path in zip(ids,paths):
            game = json.loads(path.read_bytes())
            assert game['id'] == key
            print(json.dumps(game),file=out)
