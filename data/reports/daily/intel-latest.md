# Learning and intelligence status, 2026-12-11 12:19 UTC

Corpus: **338,609 games**. Latest game: 2026-12-11T10:13:53.964048211+00:00. Leaderboard snapshot: 2026-12-11T10:14:06.835053+00:00.

Coverage: last 24 hours include **98 of our games** and **3178 games solely between other teams**. Newest other-team game: 2026-12-11T10:13:53.964048+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-10T21:49:19.680000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 322 played-version/colour groups; previous report 2026-12-10T12:04:48 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 296 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [hz7oeno1](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hz7oeno1): our v41 as black vs HYPOTHERMIA v19, 94 plies, King capturable.
- [n2sf07ip](https://www.mit.edu/~6.7980/fow/?tab=arena&game=n2sf07ip): our v41 as white vs HYPOTHERMIA v19, 59 plies, King capturable.
- [wutt3cb4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=wutt3cb4): our v41 as white vs Apricot Squad v16, 55 plies, King capturable.
- [fct9l3lf](https://www.mit.edu/~6.7980/fow/?tab=arena&game=fct9l3lf): our v41 as black vs sillygeese v32, 94 plies, King capturable.
- [meshj06m](https://www.mit.edu/~6.7980/fow/?tab=arena&game=meshj06m): our v41 as white vs sillygeese v32, 57 plies, King capturable.
- [j1mxiczc](https://www.mit.edu/~6.7980/fow/?tab=arena&game=j1mxiczc): our v41 as black vs In Pawn Sight v14, 80 plies, King capturable.
- [vjkb3tqx](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vjkb3tqx): our v41 as white vs Decent Chess Bot v7, 163 plies, King capturable.
- [tjj0eqsf](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tjj0eqsf): our v41 as black vs Decent Chess Bot v7, 94 plies, King capturable.
- [l85gnc78](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l85gnc78): our v41 as black vs minseok and friends v6, 150 plies, King capturable.
- [odh1e0tn](https://www.mit.edu/~6.7980/fow/?tab=arena&game=odh1e0tn): our v41 as white vs minseok and friends v6, 103 plies, King capturable.
- [uu0adony](https://www.mit.edu/~6.7980/fow/?tab=arena&game=uu0adony): our v41 as black vs lastMinutefoggies v9, 92 plies, King capturable.
- [u04p84zd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=u04p84zd): our v41 as white vs Ex Republics v44, 5 plies, King capturable.
- [z2nf5scc](https://www.mit.edu/~6.7980/fow/?tab=arena&game=z2nf5scc): our v41 as black vs Ex Republics v44, 6 plies, King capturable.
- [8t61f9xi](https://www.mit.edu/~6.7980/fow/?tab=arena&game=8t61f9xi): our v41 as black vs Team 319 v9, 84 plies, King capturable.
- [c9ro32bt](https://www.mit.edu/~6.7980/fow/?tab=arena&game=c9ro32bt): our v41 as white vs Team 319 v9, 95 plies, King capturable.
- [sq11x7mb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=sq11x7mb): our v41 as white vs multiagents in a bar v9, 97 plies, King capturable.
- [iwnsxj83](https://www.mit.edu/~6.7980/fow/?tab=arena&game=iwnsxj83): our v41 as black vs Preface v16, 94 plies, King capturable.
- [dcfkpjqk](https://www.mit.edu/~6.7980/fow/?tab=arena&game=dcfkpjqk): our v41 as white vs IGM v3, 97 plies, King capturable.
- [m8m2ov5u](https://www.mit.edu/~6.7980/fow/?tab=arena&game=m8m2ov5u): our v41 as black vs IGM v3, 68 plies, King capturable.
- [u1v5og0a](https://www.mit.edu/~6.7980/fow/?tab=arena&game=u1v5og0a): our v41 as black vs Knight Vision v37, 128 plies, King capturable.
