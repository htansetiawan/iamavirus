# Learning and intelligence status, 2026-12-13 10:19 UTC

Corpus: **341,433 games**. Latest game: 2026-12-12T05:07:15.070349008+00:00. Leaderboard snapshot: 2026-12-13T10:03:06.478889+00:00.

Coverage: last 24 hours include **0 of our games** and **0 games solely between other teams**. Newest other-team game: 2026-12-12T05:07:15.070349+00:00.

**Coverage warning:** the other-team feed is over 24 hours old or absent. Field-wide taxonomy is incomplete and must not be read as a current representative sample.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-12T20:33:31.880000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 271 played-version/colour groups; previous report 2026-12-12T11:23:52 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 244 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [37vb2thx](https://www.mit.edu/~6.7980/fow/?tab=arena&game=37vb2thx): our v41 as black vs frog v16, 142 plies, King capturable.
- [3rczk6fl](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3rczk6fl): our v41 as white vs frog v16, 67 plies, King capturable.
- [roq1kcvd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=roq1kcvd): our v41 as black vs Preface v16, 176 plies, King capturable.
- [vqqke3ts](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vqqke3ts): our v41 as black vs Sausage v8, 106 plies, King capturable.
- [n07qd8jx](https://www.mit.edu/~6.7980/fow/?tab=arena&game=n07qd8jx): our v41 as black vs NeuMan v21, 66 plies, King capturable.
- [mxdyqsbf](https://www.mit.edu/~6.7980/fow/?tab=arena&game=mxdyqsbf): our v41 as white vs NeuMan v21, 63 plies, King capturable.
- [y13jkcif](https://www.mit.edu/~6.7980/fow/?tab=arena&game=y13jkcif): our v41 as black vs Fogbreakers v25, 88 plies, King capturable.
- [9n6zmund](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9n6zmund): our v41 as white vs ResBot v2, 137 plies, King capturable.
- [163otlky](https://www.mit.edu/~6.7980/fow/?tab=arena&game=163otlky): our v41 as black vs ResBot v2, 94 plies, King capturable.
- [rjl3mlhl](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rjl3mlhl): our v41 as black vs bigbacknobigbrain v12, 6 plies, King capturable.
- [3957zvsr](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3957zvsr): our v41 as white vs frog v16, 95 plies, King capturable.
- [pseuwdsi](https://www.mit.edu/~6.7980/fow/?tab=arena&game=pseuwdsi): our v41 as black vs frog v16, 70 plies, King capturable.
- [5nxbh4x6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5nxbh4x6): our v41 as black vs Surprise! v19, 76 plies, King capturable.
- [ce8c6qum](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ce8c6qum): our v41 as white vs Surprise! v19, 67 plies, King capturable.
- [jepqhm3p](https://www.mit.edu/~6.7980/fow/?tab=arena&game=jepqhm3p): our v41 as white vs Farsight v63, 83 plies, King capturable.
- [mimldqcf](https://www.mit.edu/~6.7980/fow/?tab=arena&game=mimldqcf): our v41 as black vs Farsight v63, 86 plies, King capturable.
- [3mufji44](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3mufji44): our v41 as white vs Crimson Fog v8, 91 plies, King capturable.
- [co7wef3o](https://www.mit.edu/~6.7980/fow/?tab=arena&game=co7wef3o): our v41 as black vs Crimson Fog v8, 44 plies, King capturable.
- [5lzb0y22](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5lzb0y22): our v41 as white vs ADARSH v16, 17 plies, King capturable.
- [l30hstxu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l30hstxu): our v41 as black vs RATIRL v7, 214 plies, King capturable.
