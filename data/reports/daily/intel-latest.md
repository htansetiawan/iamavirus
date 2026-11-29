# Learning and intelligence status, 2026-11-29 12:06 UTC

Corpus: **295,762 games**. Latest game: 2026-11-29T10:13:13.859240877+00:00. Leaderboard snapshot: 2026-11-29T10:13:42.912414+00:00.

Coverage: last 24 hours include **182 of our games** and **3435 games solely between other teams**. Newest other-team game: 2026-11-29T10:13:13.859240+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-11-11T14:42:12.850000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 196 played-version/colour groups; previous report 2026-11-28T12:23:18 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v40; mapping unresolved: expected one release-map row for v40; found 0 | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 372 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **40**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

**Mapping update required:** expected one release-map row for v40; found 0.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [j9l565nb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=j9l565nb): our v40 as black vs duck v18, 80 plies, King capturable.
- [x50jayxm](https://www.mit.edu/~6.7980/fow/?tab=arena&game=x50jayxm): our v40 as white vs Gravel Road v18, 107 plies, King capturable.
- [kuu07xhr](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kuu07xhr): our v40 as white vs Resting Bishop Faces v13, 79 plies, King capturable.
- [lwfmupdj](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lwfmupdj): our v40 as white vs Knight Vision v37, 89 plies, King capturable.
- [tzv7uz18](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tzv7uz18): our v40 as black vs Knight Vision v37, 86 plies, King capturable.
- [suf6usgm](https://www.mit.edu/~6.7980/fow/?tab=arena&game=suf6usgm): our v40 as black vs HYPOTHERMIA v21, 110 plies, King capturable.
- [ln97ups5](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ln97ups5): our v40 as black vs Fogitos v10, 92 plies, King capturable.
- [v06g4wd2](https://www.mit.edu/~6.7980/fow/?tab=arena&game=v06g4wd2): our v40 as white vs Fogitos v10, 59 plies, King capturable.
- [a279v9dl](https://www.mit.edu/~6.7980/fow/?tab=arena&game=a279v9dl): our v40 as black vs Fogitos v10, 118 plies, King capturable.
- [v8tug296](https://www.mit.edu/~6.7980/fow/?tab=arena&game=v8tug296): our v40 as black vs Cross-Registered Players v2, 90 plies, King capturable.
- [l8zsyu5m](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l8zsyu5m): our v40 as black vs duck v18, 98 plies, King capturable.
- [ottrqqjg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ottrqqjg): our v40 as white vs duck v18, 81 plies, King capturable.
- [wctmnfzm](https://www.mit.edu/~6.7980/fow/?tab=arena&game=wctmnfzm): our v40 as white vs HYPOTHERMIA v21, 103 plies, King capturable.
- [9jyw2ts4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9jyw2ts4): our v40 as black vs Decent Chess Bot v7, 108 plies, King capturable.
- [ym0rslq0](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ym0rslq0): our v40 as black vs Farsight v46, 76 plies, King capturable.
- [0g6eqe92](https://www.mit.edu/~6.7980/fow/?tab=arena&game=0g6eqe92): our v40 as black vs fog remover v5, 36 plies, King capturable.
- [sf1ebw3k](https://www.mit.edu/~6.7980/fow/?tab=arena&game=sf1ebw3k): our v40 as black vs Cross-Registered Players v2, 80 plies, King capturable.
- [hzduy1ng](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hzduy1ng): our v40 as black vs Magnus Monte Carlsen v5, 86 plies, King capturable.
- [px175v88](https://www.mit.edu/~6.7980/fow/?tab=arena&game=px175v88): our v40 as white vs Magnus Monte Carlsen v5, 79 plies, King capturable.
- [kcifpo0c](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kcifpo0c): our v40 as black vs HYPOTHERMIA v21, 78 plies, King capturable.
