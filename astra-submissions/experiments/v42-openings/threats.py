"""Which side produced unseen threats and how often did they decide the game?"""
import json
import sys
from collections import Counter, defaultdict

from book import load, SIDES, TEACHER
from study import US
from referee import FowBoard
import chess


def tally(game):
    board = FowBoard()
    frames = game['frames']
    sides = [Counter() for _ in SIDES]
    for i, f in enumerate(frames[1:], 1):
        side = (i-1) % 2
        move = chess.Move.from_uci(f['move'])
        board.push(move)
        # Need a reply for the following labels.
        if i + 1 == len(frames):
            break
        attacks = board.attackers(not board.turn, board.king(board.turn))
        attacker, defender = sides[side], sides[1-side]
        attacker['moves'] += 1
        defender['decisions'] += 1
        if not attacks:
            continue
        opp = SIDES[1-side]
        concealed = all(f[opp][square]=='?' for square in attacks)
        unchanged = f[opp] == frames[i-1][opp]
        # A discovered line, in the strict sense of a stationary attacker.
        discovered = any(frames[i-1]['board'][sq] == f['board'][sq] for sq in attacks)
        converted = (i+2 == len(frames) and game['reason']=='King capturable' and
                     game['result']==('1-0','0-1')[side])
        for category, matched in [('attack', True), ('hidden', concealed),
                                  ('silent', concealed and unchanged),
                                  ('discovered_silent', concealed and unchanged and discovered)]:
            if matched:
                attacker[category] += 1
                attacker[category+'_converted'] += converted
                defender[category+'_received'] += 1
                defender[category+'_lost'] += converted
    return sides


def report(games):
    stats = {name:defaultdict(Counter) for name in [US,TEACHER]}
    for g in games:
        counts = tally(g)
        for i, color in enumerate(SIDES):
            if g[color] in stats:
                opp = SIDES[1-i]
                stats[g[color]][i, g[opp], g[opp+'Version']].update(counts[i])
    common = stats[US].keys() & stats[TEACHER].keys()
    # Raw opportunity counts in overlapping matchups. Frequencies of cells differ.
    out = {}
    for team, groups in stats.items():
        totals = Counter()
        for k in sorted(common):
            totals.update(groups[k])
        out[team] = totals
    return out


if __name__ == '__main__':
    print(json.dumps(report(load(sys.argv[1:])), indent=2))
