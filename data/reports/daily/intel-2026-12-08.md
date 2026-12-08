# Learning and intelligence status, 2026-12-08 11:09 UTC

Corpus: **326,451 games**. Latest game: 2026-12-08T10:14:41.079219403+00:00. Leaderboard snapshot: 2026-12-08T10:15:17.309763+00:00.

Coverage: last 24 hours include **130 of our games** and **1136 games solely between other teams**. Newest other-team game: 2026-12-08T10:14:41.079219+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-07T20:31:30.400000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 296 played-version/colour groups; previous report 2026-12-07T12:44:39 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 357 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [tskb7xlw](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tskb7xlw): our v41 as white vs Ex Republics v44, 9 plies, King capturable.
- [i111y7f3](https://www.mit.edu/~6.7980/fow/?tab=arena&game=i111y7f3): our v41 as black vs Ex Republics v44, 6 plies, King capturable.
- [abbc2t18](https://www.mit.edu/~6.7980/fow/?tab=arena&game=abbc2t18): our v41 as black vs 2jesters1king v6, 80 plies, King capturable.
- [kau9cgn2](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kau9cgn2): our v41 as white vs In Pawn Sight v14, 57 plies, King capturable.
- [yubg4it6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=yubg4it6): our v41 as black vs Fogbreakers v25, 72 plies, King capturable.
- [o08urx1k](https://www.mit.edu/~6.7980/fow/?tab=arena&game=o08urx1k): our v41 as white vs Surprise! v19, 67 plies, King capturable.
- [xsx7i0me](https://www.mit.edu/~6.7980/fow/?tab=arena&game=xsx7i0me): our v41 as black vs Team 319 v3, 136 plies, King capturable.
- [asvyue2u](https://www.mit.edu/~6.7980/fow/?tab=arena&game=asvyue2u): our v41 as black vs Next v21, 60 plies, King capturable.
- [kxds5t6b](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kxds5t6b): our v41 as black vs Ex Republics v44, 6 plies, King capturable.
- [cgd9nus1](https://www.mit.edu/~6.7980/fow/?tab=arena&game=cgd9nus1): our v41 as white vs Ex Republics v44, 9 plies, King capturable.
- [p5tapchq](https://www.mit.edu/~6.7980/fow/?tab=arena&game=p5tapchq): our v41 as black vs frog v15, 72 plies, King capturable.
- [u2cu98fl](https://www.mit.edu/~6.7980/fow/?tab=arena&game=u2cu98fl): our v41 as black vs Instructors v4, 82 plies, King capturable.
- [r3bq8otu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=r3bq8otu): our v41 as white vs fog remover v9, 127 plies, King capturable.
- [jiyw5bhp](https://www.mit.edu/~6.7980/fow/?tab=arena&game=jiyw5bhp): our v41 as black vs frog v15, 164 plies, King capturable.
- [n4w4a3kd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=n4w4a3kd): our v41 as white vs frog v15, 101 plies, King capturable.
- [cij8od8h](https://www.mit.edu/~6.7980/fow/?tab=arena&game=cij8od8h): our v41 as white vs Next v21, 95 plies, King capturable.
- [xbcl1h5c](https://www.mit.edu/~6.7980/fow/?tab=arena&game=xbcl1h5c): our v41 as black vs Next v21, 78 plies, King capturable.
- [c9wpa571](https://www.mit.edu/~6.7980/fow/?tab=arena&game=c9wpa571): our v41 as white vs In Pawn Sight v14, 139 plies, King capturable.
- [179hut5y](https://www.mit.edu/~6.7980/fow/?tab=arena&game=179hut5y): our v41 as black vs In Pawn Sight v14, 64 plies, King capturable.
- [afoj6n9z](https://www.mit.edu/~6.7980/fow/?tab=arena&game=afoj6n9z): our v41 as black vs HYPOTHERMIA v19, 66 plies, King capturable.
