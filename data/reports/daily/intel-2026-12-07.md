# Learning and intelligence status, 2026-12-07 12:54 UTC

Corpus: **325,179 games**. Latest game: 2026-12-07T10:09:24.286725099+00:00. Leaderboard snapshot: 2026-12-07T10:09:47.387183+00:00.

Coverage: last 24 hours include **132 of our games** and **3261 games solely between other teams**. Newest other-team game: 2026-12-07T10:09:24.286725+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-05T20:30:40.800000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 302 played-version/colour groups; previous report 2026-12-05T12:01:33 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 380 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [02ursb0f](https://www.mit.edu/~6.7980/fow/?tab=arena&game=02ursb0f): our v41 as white vs HYPOTHERMIA v21, 113 plies, King capturable.
- [j2am1jkk](https://www.mit.edu/~6.7980/fow/?tab=arena&game=j2am1jkk): our v41 as black vs HYPOTHERMIA v21, 82 plies, King capturable.
- [od3umkpk](https://www.mit.edu/~6.7980/fow/?tab=arena&game=od3umkpk): our v41 as white vs HYPOTHERMIA v21, 133 plies, King capturable.
- [51kb7vna](https://www.mit.edu/~6.7980/fow/?tab=arena&game=51kb7vna): our v41 as black vs HYPOTHERMIA v21, 84 plies, King capturable.
- [ve9q6xro](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ve9q6xro): our v41 as white vs frog v15, 99 plies, King capturable.
- [7oaf3mqg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7oaf3mqg): our v41 as black vs TUM v13, 92 plies, King capturable.
- [g4b4hhc7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=g4b4hhc7): our v41 as black vs IDK v1, 94 plies, King capturable.
- [5uzdr6kd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5uzdr6kd): our v41 as white vs IDK v1, 79 plies, King capturable.
- [4qguehh9](https://www.mit.edu/~6.7980/fow/?tab=arena&game=4qguehh9): our v41 as black vs duck v27, 98 plies, King capturable.
- [qpm5hbs6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=qpm5hbs6): our v41 as black vs bigbacknobigbrain v8, 6 plies, King capturable.
- [vc61du0j](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vc61du0j): our v41 as white vs Magnus RLsen v14, 219 plies, King capturable.
- [3ja0ct52](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3ja0ct52): our v41 as black vs Magnus RLsen v14, 44 plies, King capturable.
- [63jhjn9s](https://www.mit.edu/~6.7980/fow/?tab=arena&game=63jhjn9s): our v41 as black vs In Pawn Sight v14, 90 plies, King capturable.
- [ws3nlx1q](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ws3nlx1q): our v41 as white vs Strongly Invisible v42, 75 plies, King capturable.
- [4a2g68pu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=4a2g68pu): our v41 as black vs Strongly Invisible v42, 56 plies, King capturable.
- [oyg23tu6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=oyg23tu6): our v41 as black vs Team 319 v7, 122 plies, King capturable.
- [4rwguq94](https://www.mit.edu/~6.7980/fow/?tab=arena&game=4rwguq94): our v41 as black vs duck v27, 80 plies, King capturable.
- [omzne3xy](https://www.mit.edu/~6.7980/fow/?tab=arena&game=omzne3xy): our v41 as black vs Magnus RLsen v14, 50 plies, King capturable.
- [oqbkjh76](https://www.mit.edu/~6.7980/fow/?tab=arena&game=oqbkjh76): our v41 as white vs Next v20, 81 plies, King capturable.
- [baxnot8z](https://www.mit.edu/~6.7980/fow/?tab=arena&game=baxnot8z): our v41 as black vs Next v20, 10 plies, King capturable.
