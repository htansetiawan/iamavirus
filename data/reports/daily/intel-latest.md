# Learning and intelligence status, 2026-12-24 10:05 UTC

Corpus: **341,433 games**. Latest game: 2026-12-12T05:07:15.070349008+00:00. Leaderboard snapshot: 2026-12-21T10:09:48.698244+00:00.

Coverage: last 24 hours include **0 of our games** and **0 games solely between other teams**. Newest other-team game: 2026-12-12T05:07:15.070349+00:00.

**Coverage warning:** the other-team feed is over 24 hours old or absent. Field-wide taxonomy is incomplete and must not be read as a current representative sample.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-13T17:52:23.610000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 0 played-version/colour groups; previous report 2026-12-23T10:08:40 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 0 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

