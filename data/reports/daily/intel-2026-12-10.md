# Learning and intelligence status, 2026-12-10 12:11 UTC

Corpus: **334,996 games**. Latest game: 2026-12-10T10:06:03.837706001+00:00. Leaderboard snapshot: 2026-12-10T10:06:06.686352+00:00.

Coverage: last 24 hours include **90 of our games** and **3348 games solely between other teams**. Newest other-team game: 2026-12-10T10:06:03.837706+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-09T20:15:28.880000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 302 played-version/colour groups; previous report 2026-12-09T12:23:54 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 297 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [7k28110i](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7k28110i): our v41 as white vs Mu1tip13 @g3nt$ v15, 71 plies, King capturable.
- [7wqiaju2](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7wqiaju2): our v41 as black vs fog remover v13, 6 plies, King capturable.
- [ph601cvf](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ph601cvf): our v41 as black vs minseok and friends v6, 74 plies, King capturable.
- [alxngf2u](https://www.mit.edu/~6.7980/fow/?tab=arena&game=alxngf2u): our v41 as white vs Fogitos v13, 85 plies, King capturable.
- [1cxwswhg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=1cxwswhg): our v41 as black vs Fogitos v13, 90 plies, King capturable.
- [9r5uf5nh](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9r5uf5nh): our v41 as black vs Troup v8, 74 plies, King capturable.
- [9cck7l37](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9cck7l37): our v41 as black vs Magnus Monte Carlsen v5, 60 plies, King capturable.
- [slqu5tei](https://www.mit.edu/~6.7980/fow/?tab=arena&game=slqu5tei): our v41 as white vs Magnus Monte Carlsen v5, 63 plies, King capturable.
- [fw2zlkm5](https://www.mit.edu/~6.7980/fow/?tab=arena&game=fw2zlkm5): our v41 as white vs Gravel Road v18, 63 plies, King capturable.
- [jj7gvyit](https://www.mit.edu/~6.7980/fow/?tab=arena&game=jj7gvyit): our v41 as black vs Magnus Monte Carlsen v5, 82 plies, King capturable.
- [m513gqs4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=m513gqs4): our v41 as black vs 2jesters1king v6, 98 plies, King capturable.
- [ml2ga46u](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ml2ga46u): our v41 as white vs 2jesters1king v6, 99 plies, King capturable.
- [78fy8k3n](https://www.mit.edu/~6.7980/fow/?tab=arena&game=78fy8k3n): our v41 as black vs duck v28, 96 plies, King capturable.
- [4mu2rwi7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=4mu2rwi7): our v41 as white vs duck v28, 95 plies, King capturable.
- [zxx4b6jk](https://www.mit.edu/~6.7980/fow/?tab=arena&game=zxx4b6jk): our v41 as white vs lastMinutefoggies v7, 89 plies, King capturable.
- [04nopg72](https://www.mit.edu/~6.7980/fow/?tab=arena&game=04nopg72): our v41 as black vs lastMinutefoggies v7, 88 plies, King capturable.
- [hjkmllzc](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hjkmllzc): our v41 as black vs Gravel Road v18, 90 plies, King capturable.
- [9el23mr2](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9el23mr2): our v41 as white vs Gravel Road v18, 69 plies, King capturable.
- [nu8o151r](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nu8o151r): our v41 as black vs In Pawn Sight v14, 58 plies, King capturable.
- [fhe9gk5s](https://www.mit.edu/~6.7980/fow/?tab=arena&game=fhe9gk5s): our v41 as white vs Greek Gift v37, 115 plies, King capturable.
