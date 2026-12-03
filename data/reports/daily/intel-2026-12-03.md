# Learning and intelligence status, 2026-12-03 12:04 UTC

Corpus: **311,422 games**. Latest game: 2026-12-03T10:13:17.216956644+00:00. Leaderboard snapshot: 2026-12-03T10:13:33.706600+00:00.

Coverage: last 24 hours include **120 of our games** and **3383 games solely between other teams**. Newest other-team game: 2026-12-03T10:13:17.216956+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-02T18:03:41.620000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 276 played-version/colour groups; previous report 2026-12-02T10:42:55 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 412 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [v7787zzr](https://www.mit.edu/~6.7980/fow/?tab=arena&game=v7787zzr): our v41 as white vs baby there's no plane v10, 35 plies, King capturable.
- [2saobp2e](https://www.mit.edu/~6.7980/fow/?tab=arena&game=2saobp2e): our v41 as black vs HYPOTHERMIA v21, 66 plies, King capturable.
- [vmi65de6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vmi65de6): our v41 as white vs Trojan Horse v17, 91 plies, King capturable.
- [qd2zk6tj](https://www.mit.edu/~6.7980/fow/?tab=arena&game=qd2zk6tj): our v41 as black vs Mist Opportunities v2, 138 plies, King capturable.
- [l2cg2rpq](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l2cg2rpq): our v41 as white vs Foggy Fischer v18, 103 plies, King capturable.
- [cz6pmjel](https://www.mit.edu/~6.7980/fow/?tab=arena&game=cz6pmjel): our v41 as black vs Preface v11, 90 plies, King capturable.
- [x2y10epi](https://www.mit.edu/~6.7980/fow/?tab=arena&game=x2y10epi): our v41 as white vs Preface v11, 83 plies, King capturable.
- [i1wzcf3i](https://www.mit.edu/~6.7980/fow/?tab=arena&game=i1wzcf3i): our v41 as white vs In Pawn Sight v14, 65 plies, King capturable.
- [01zj0gh8](https://www.mit.edu/~6.7980/fow/?tab=arena&game=01zj0gh8): our v41 as black vs sillygeese v28, 96 plies, King capturable.
- [hrcuyj2v](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hrcuyj2v): our v41 as white vs sillygeese v28, 97 plies, King capturable.
- [invj7b27](https://www.mit.edu/~6.7980/fow/?tab=arena&game=invj7b27): our v41 as black vs Gravel Road v18, 72 plies, King capturable.
- [9buz1inb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9buz1inb): our v41 as black vs Gravel Road v18, 136 plies, King capturable.
- [7jyqc5zn](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7jyqc5zn): our v41 as black vs multiagents in a bar v3, 86 plies, King capturable.
- [03ux6qwt](https://www.mit.edu/~6.7980/fow/?tab=arena&game=03ux6qwt): our v41 as black vs Cranberry Lemon v15, 98 plies, King capturable.
- [aeh930ew](https://www.mit.edu/~6.7980/fow/?tab=arena&game=aeh930ew): our v41 as white vs Troup v5, 103 plies, King capturable.
- [5ub3a3x1](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5ub3a3x1): our v41 as black vs Troup v5, 96 plies, King capturable.
- [da7jd209](https://www.mit.edu/~6.7980/fow/?tab=arena&game=da7jd209): our v41 as black vs Trojan Horse v17, 70 plies, King capturable.
- [ay2qi6z7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ay2qi6z7): our v41 as white vs Fogitos v10, 81 plies, King capturable.
- [lt99tztd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lt99tztd): our v41 as black vs Fogitos v10, 64 plies, King capturable.
- [zdgn8j9n](https://www.mit.edu/~6.7980/fow/?tab=arena&game=zdgn8j9n): our v41 as black vs Cranberry Lemon v15, 106 plies, King capturable.
