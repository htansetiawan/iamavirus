# Learning and intelligence status, 2026-12-04 11:55 UTC

Corpus: **315,248 games**. Latest game: 2026-12-04T10:09:55.070412188+00:00. Leaderboard snapshot: 2026-12-04T10:10:21.366547+00:00.

Coverage: last 24 hours include **122 of our games** and **3448 games solely between other teams**. Newest other-team game: 2026-12-04T10:09:55.070412+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-03T18:49:19.420000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 292 played-version/colour groups; previous report 2026-12-03T11:55:32 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 411 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [du0v2r8x](https://www.mit.edu/~6.7980/fow/?tab=arena&game=du0v2r8x): our v41 as black vs Troup v6, 140 plies, King capturable.
- [25r9zkbg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=25r9zkbg): our v41 as white vs Troup v6, 49 plies, King capturable.
- [08g13qgh](https://www.mit.edu/~6.7980/fow/?tab=arena&game=08g13qgh): our v41 as black vs TUM v13, 56 plies, King capturable.
- [mvisbecu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=mvisbecu): our v41 as white vs Gravel Road v18, 91 plies, King capturable.
- [ls1tsxet](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ls1tsxet): our v41 as black vs Gravel Road v18, 82 plies, King capturable.
- [3ol3rzea](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3ol3rzea): our v41 as white vs Decent Chess Bot v7, 97 plies, King capturable.
- [rw521dbv](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rw521dbv): our v41 as black vs Troup v6, 114 plies, King capturable.
- [fikhtcr9](https://www.mit.edu/~6.7980/fow/?tab=arena&game=fikhtcr9): our v41 as black vs frog v9, 142 plies, King capturable.
- [yvs7hnz7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=yvs7hnz7): our v41 as black vs Gravel Road v18, 56 plies, King capturable.
- [ibnca2ga](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ibnca2ga): our v41 as white vs Team 319 v4, 107 plies, King capturable.
- [cgg16811](https://www.mit.edu/~6.7980/fow/?tab=arena&game=cgg16811): our v41 as black vs Cross-Registered Players v2, 90 plies, King capturable.
- [nc1vdl77](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nc1vdl77): our v41 as black vs IGM v3, 104 plies, King capturable.
- [c56lg2jw](https://www.mit.edu/~6.7980/fow/?tab=arena&game=c56lg2jw): our v41 as black vs In Pawn Sight v14, 78 plies, King capturable.
- [erzc9leu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=erzc9leu): our v41 as white vs Troup v5, 115 plies, King capturable.
- [3r0p4vsp](https://www.mit.edu/~6.7980/fow/?tab=arena&game=3r0p4vsp): our v41 as black vs Troup v5, 86 plies, King capturable.
- [kd20kuaz](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kd20kuaz): our v41 as white vs baby there's no plane v10, 35 plies, King capturable.
- [yqtvjs44](https://www.mit.edu/~6.7980/fow/?tab=arena&game=yqtvjs44): our v41 as white vs Gravel Road v18, 71 plies, King capturable.
- [eencrjxo](https://www.mit.edu/~6.7980/fow/?tab=arena&game=eencrjxo): our v41 as white vs Tiger v12, 63 plies, King capturable.
- [8hbsnnec](https://www.mit.edu/~6.7980/fow/?tab=arena&game=8hbsnnec): our v41 as white vs Fogbreakers v25, 139 plies, King capturable.
- [36ikw7rt](https://www.mit.edu/~6.7980/fow/?tab=arena&game=36ikw7rt): our v41 as black vs Fogbreakers v25, 60 plies, King capturable.
