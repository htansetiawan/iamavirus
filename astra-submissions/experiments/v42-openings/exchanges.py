"""How often is a sustained deficit first seen at the end of a same-square trade?"""
from collections import Counter
import json
import sys

from book import SIDES, TEACHER, load
from study import US, material


def beginning(g, side):
    frames = g['frames']
    mats = [(1-2*side)*material(f['board']) for f in frames]
    first = next((i for i in range(1,len(mats)-3) if all(abs(v)>=3 and v*mats[i]>0
                  for v in mats[i:i+4])), None)
    if not first or mats[first]>0:
        return None
    square = frames[first]['move'][2:4]
    target = ord(square[0])-97 + 8*(int(square[1])-1)
    start = first
    while start>1 and frames[start-1]['move'][2:4]==square:
        start -= 1
    count = sum(frames[i-1]['board'][target] != '-' for i in range(start,first+1))
    return dict(start=start, ply=first, captures=count,
                moves=[f['move'] for f in frames[start:first+1]],
                deficit=-mats[first], before=mats[start-1])


def report(games):
    rows = {US:Counter(), TEACHER:Counter()}
    for g in games:
        for side, c in enumerate(SIDES):
            if g[c] not in rows:
                continue
            row = rows[g[c]]
            row['games'] += 1
            gap = beginning(g,side)
            if not gap:
                continue
            row['behind'] += 1
            row['late'] += gap['ply']>40
            row['by_ply_40'] += gap['ply']<=40
            row['two_or_more'] += gap['captures']>=2
            row['three_or_more'] += gap['captures']>=3
    return rows


if __name__ == '__main__':
    print(json.dumps(report(load(sys.argv[1:])),indent=2))
