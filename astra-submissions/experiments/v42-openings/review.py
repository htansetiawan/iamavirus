"""Audit each local game from the initial board before summarizing a duel."""
import argparse
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
import referee

from study import later
from book import SIDES


def audit(path):
    game = json.loads(path.read_text())
    b = referee.FowBoard()
    rep = Counter({referee.position_key(b):1})
    index = int(path.stem)
    side = index % 2
    frames = game['frames']
    assert not game.get('studentReports') and not game.get('reports')
    for i, f in enumerate(frames):
        if i:
            b.push_uci(f['move'])
            rep[referee.position_key(b)] += 1
        expected = referee.make_frame(b, f['clocks'], f['move'])
        assert all(f[k]==expected[k] for k in ('white','black','ply','board'))
        end = referee.outcome(b,rep)
        if i < len(frames)-1:
            assert end is None
    assert end == (game['result'], game['reason'])
    assert min(min(f['clocks']) for f in frames) > 0
    stderr = game['privateDiagnostics'][SIDES[side]]
    # The front end sometimes declines a legal en passant in a capped belief.
    # Record the search proposal separately from the actual referee-verified move.
    fallbacks = []
    for c, trace in game['privateDiagnostics'].items():
        for alert in re.finditer(r'mist: (\S+) is not legal on every board',trace):
            follow = re.search(r'mist: n=(\d+) .*?move=(\w+)', trace[alert.end():])
            assert follow and int(follow[1]) > 5
            ply = 2*int(follow[1])-1+SIDES.index(c)
            assert frames[ply]['move'] == follow[2]
            before = referee.FowBoard()
            for f in frames[1:ply]:
                before.push_uci(f['move'])
            proposal = before.parse_uci(alert[1])
            assert before.is_en_passant(proposal)
            fallbacks.append(dict(side=c, ply=ply, ep_declined=alert[1], played=follow[2]))
    first, score = later(game,side)
    return dict(seed=2+index//2, side=SIDES[side], score=score, plies=len(frames)-1,
                reason=game['reason'], warnings=game['warnings'], first_gap=first, fallbacks=fallbacks,
                opening=' '.join(f['move'] for f in frames[1:11]),
                book_log_count=stderr.count('astra: opening'),
                screen_log_count=stderr.count('astra: recapture'),
                clocks=frames[-1]['clocks'],
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root', type=Path)
    args = cli.parse_args()
    result = {}
    for group, n in [('quick',20),('full',2),('v42quick',10),('v42full',2)]:
        folder = args.root / group
        assert len(list(folder.glob('*.json'))) == n
        games = [audit(folder/f'{i:03}.json') for i in range(n)]
        result[group] = dict(score=sum(g['score'] for g in games), games=games,
                             frames=sum(g['plies']+1 for g in games))
    print(json.dumps(result,indent=2))
