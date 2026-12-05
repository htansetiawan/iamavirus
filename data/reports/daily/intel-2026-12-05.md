# Learning and intelligence status, 2026-12-05 12:09 UTC

Corpus: **319,107 games**. Latest game: 2026-12-05T10:14:32.427631276+00:00. Leaderboard snapshot: 2026-12-05T10:14:56.721934+00:00.

Coverage: last 24 hours include **142 of our games** and **3384 games solely between other teams**. Newest other-team game: 2026-12-05T10:14:32.427631+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-04T18:27:34.580000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 300 played-version/colour groups; previous report 2026-12-04T11:52:39 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 395 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [ifgzpwrv](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ifgzpwrv): our v41 as white vs minseok and friends v5, 107 plies, King capturable.
- [i2p2atl4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=i2p2atl4): our v41 as white vs Cranberry Lemon v15, 165 plies, King capturable.
- [jjo4av71](https://www.mit.edu/~6.7980/fow/?tab=arena&game=jjo4av71): our v41 as black vs Next v18, 10 plies, King capturable.
- [rt472thi](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rt472thi): our v41 as white vs Greek Gift v36, 77 plies, King capturable.
- [5yi1qi74](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5yi1qi74): our v41 as black vs HYPOTHERMIA v21, 78 plies, King capturable.
- [lxul7pb4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lxul7pb4): our v41 as white vs HYPOTHERMIA v21, 69 plies, King capturable.
- [dibg2e17](https://www.mit.edu/~6.7980/fow/?tab=arena&game=dibg2e17): our v41 as white vs Next v18, 89 plies, King capturable.
- [o77al0c9](https://www.mit.edu/~6.7980/fow/?tab=arena&game=o77al0c9): our v41 as black vs Next v18, 38 plies, King capturable.
- [3rxp01w7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3rxp01w7): our v41 as black vs Trojan Horse v17, 90 plies, King capturable.
- [lbmhnsov](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lbmhnsov): our v41 as white vs Cranberry Lemon v15, 79 plies, King capturable.
- [qjs2c9pe](https://www.mit.edu/~6.7980/fow/?tab=arena&game=qjs2c9pe): our v41 as black vs Next v18, 10 plies, King capturable.
- [ge64tpvj](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ge64tpvj): our v41 as white vs baby there's no plane v11, 29 plies, King capturable.
- [td8kno59](https://www.mit.edu/~6.7980/fow/?tab=arena&game=td8kno59): our v41 as white vs Strongly Invisible v42, 59 plies, King capturable.
- [zo1scvei](https://www.mit.edu/~6.7980/fow/?tab=arena&game=zo1scvei): our v41 as black vs Fogbreakers v25, 82 plies, King capturable.
- [plexsc7q](https://www.mit.edu/~6.7980/fow/?tab=arena&game=plexsc7q): our v41 as white vs Foggy Fischer v18, 93 plies, King capturable.
- [g7pjd347](https://www.mit.edu/~6.7980/fow/?tab=arena&game=g7pjd347): our v41 as white vs In Pawn Sight v14, 105 plies, King capturable.
- [nhv8k2b1](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nhv8k2b1): our v41 as black vs In Pawn Sight v14, 94 plies, King capturable.
- [g9aqfieb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=g9aqfieb): our v41 as white vs Gravel Road v18, 117 plies, King capturable.
- [u7yykapo](https://www.mit.edu/~6.7980/fow/?tab=arena&game=u7yykapo): our v41 as black vs Gravel Road v18, 102 plies, King capturable.
- [uc1ve1jo](https://www.mit.edu/~6.7980/fow/?tab=arena&game=uc1ve1jo): our v41 as black vs Preface v12, 74 plies, King capturable.
