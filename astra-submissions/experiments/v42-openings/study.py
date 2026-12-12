"""Descriptive matched comparison and one-action audit, using the course starter venv."""
import json
import sys
from collections import Counter, defaultdict
from statistics import mean

from book import TEACHER, SIDES, SPLIT, load, examples, fit
from referee import FowBoard

US = 'IAmAVirus'


def material(board):
    return sum(v * (board.count(p) - board.count(p.lower())) for p, v in zip('PNBRQ', (1,3,3,5,9)))


def features(g, side):
    f = g['frames']
    sign = 1 if side == 0 else -1
    score = .5 + .5 * sign * {'1-0':1, '0-1':-1, '1/2-1/2':0}[g['result']]
    moves = [u['move'] for u in f[1+side::2]]
    opp = [u['move'] for u in f[2-side::2]]
    mat = [sign * material(u['board']) for u in f]
    # A three-pawn gap persisting four consecutive plies, first such gap through ply 40.
    first = next((s for i in range(1, min(41, len(mat)-3)) for s in [1,-1]
                  if all(s*v >= 3 for v in mat[i:i+4])), 0)
    short = len(f) <= 21 and score == 0
    queen = any(u[:2] == ('d1','d8')[side] and f[side+2*i]['board'][3+56*side] == 'Qq'[side]
                for i,u in enumerate(moves[:4]))
    return dict(score=score, short_loss=short, short_win=len(f)<=21 and score==1,
                raid_loss=short and ('d8a5','d1a4')[side] in opp,
                early_queen=queen, behind=first==-1, ahead=first==1,
                castled20=any(m in ('e1g1','e1c1','e8g8','e8c8') for m in moves[:10]))


def aggregate(rows):
    return dict(n=len(rows), **{k:sum(r[k] for r in rows) for k in rows[0]})


def later(g, side):
    """The first sustained lead after either player goes three pawns up."""
    f = g['frames']
    score = .5 + .5 * (1-2*side) * {'1-0':1, '0-1':-1, '1/2-1/2':0}[g['result']]
    mat = [(1-2*side)*material(u['board']) for u in f]
    first = next((s for i in range(1, len(mat)-3) for s in [1,-1]
                  if all(s*v >= 3 for v in mat[i:i+4])), 0)
    return {1:'first_ahead', 0:'neither', -1:'first_behind'}[first], score


def repertoire(games, name, version=None):
    starts, seconds = Counter(), Counter()
    score = Counter()
    for g in games:
        for side, color in enumerate(SIDES):
            if g[color] != name or (version and g[color+'Version'] != version):
                continue
            f = g['frames']
            if side and len(f)>2:
                starts[f[2]['move']] += 1
            if not side and len(f)>3:
                seconds[f[3]['move']] += 1
            state, points = later(g, side)
            score[state] += 1
            score[state + '_points'] += points
    return dict(black_first=starts, white_second=seconds, sustained=score)


def study(games):
    panels = {n:defaultdict(list) for n in (US, TEACHER)}
    for g in games:
        for side, color in enumerate(SIDES):
            opp = SIDES[1-side]
            if g[color] in panels:
                panels[g[color]][(side,g[opp],g[opp+'Version'])].append(features(g,side))
    common = panels[US].keys() & panels[TEACHER].keys()
    result = dict(shared_cells=len(common), shared_teams=len({k[1] for k in common}))
    for name, panel in panels.items():
        raw = [r for rows in panel.values() for r in rows]
        matched = {feat:round(mean(mean(r[feat] for r in panel[k]) for k in common),5)
                   for feat in raw[0]}
        result[name] = dict(all=aggregate(raw), opening=repertoire(games, name),
                            matched_n=sum(len(panel[k]) for k in common),
                            common_equal_cell_rates=matched)
    return result


def audit(games, table):
    out = defaultdict(Counter)
    for g in games:
        if g['createdAt'] < SPLIT:
            continue
        for side, color in enumerate(SIDES):
            if g[color] not in (US,TEACHER):
                continue
            c = out[g[color]]
            c['seats'] += 1
            board = FowBoard()
            for key, played, ply in examples(g, side):
                c['positions'] += 1
                while len(board.move_stack) < ply:
                    board.push_uci(g['frames'][len(board.move_stack)+1]['move'])
                if key not in table:
                    continue
                c['supported'] += 1
                c['played_in_support'] += played in table[key]
                for m in table[key]:
                    board.push_uci(m)  # course legality check, including FOW castling
                    c['actions'] += 1
                    c['fatal'] += board.is_attacked_by(board.turn, board.king(not board.turn))
                    board.pop()
    return out


if __name__ == '__main__':
    archive = list(load([sys.argv[1]]))
    table, ids = fit(archive)
    fresh = list(load(sys.argv[2:]))
    assert len({g['id'] for g in archive+fresh}) == len(archive+fresh)
    print(json.dumps(dict(fit_games=len(ids), keys=len(table), actions=sum(map(len,table.values())),
                          archived=study(archive), later_archive=audit(archive,table),
                          fresh=audit(fresh,table), greek_v43=repertoire(fresh,TEACHER,43),
                          greek_v43_audit=audit([g for g in fresh if any(g[c]==TEACHER and
                             g[c+'Version']==43 for c in SIDES)],table)), indent=2))
