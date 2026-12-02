# Learning and intelligence status, 2026-12-02 10:53 UTC

Corpus: **307,609 games**. Latest game: 2026-12-02T10:03:28.669639583+00:00. Leaderboard snapshot: 2026-12-02T10:03:23.570457+00:00.

Coverage: last 24 hours include **134 of our games** and **3690 games solely between other teams**. Newest other-team game: 2026-12-02T10:03:28.669639+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-11-29T15:11:57.480000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 254 played-version/colour groups; previous report 2026-12-01T12:17:30 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v38; 359,889 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 404 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **38**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v38-mist-c-allchildren.zip`, SHA-256 `ba6610f299c1589118ae335f3c46fbff802bf158456db9260ac911dce0d4f69f`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [2i0v99cn](https://www.mit.edu/~6.7980/fow/?tab=arena&game=2i0v99cn): our v38 as black vs ADARSH v16, 106 plies, King capturable.
- [5sk7lire](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5sk7lire): our v38 as white vs ADARSH v16, 17 plies, King capturable.
- [7djbk8u6](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7djbk8u6): our v38 as white vs Ex Republics v35, 95 plies, King capturable.
- [dk0n0tz3](https://www.mit.edu/~6.7980/fow/?tab=arena&game=dk0n0tz3): our v38 as black vs Ex Republics v35, 94 plies, King capturable.
- [1km7raw7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=1km7raw7): our v38 as black vs Foggy Fischer v18, 84 plies, King capturable.
- [sqy2250z](https://www.mit.edu/~6.7980/fow/?tab=arena&game=sqy2250z): our v38 as white vs Foggy Fischer v18, 75 plies, King capturable.
- [ds4opa36](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ds4opa36): our v38 as black vs Fogbreakers v25, 88 plies, King capturable.
- [nplp5p8n](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nplp5p8n): our v38 as white vs Greek Gift v35, 75 plies, King capturable.
- [lzh9wf4o](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lzh9wf4o): our v38 as white vs duck v20, 73 plies, King capturable.
- [n2wp4l3n](https://www.mit.edu/~6.7980/fow/?tab=arena&game=n2wp4l3n): our v38 as black vs duck v20, 40 plies, King capturable.
- [0y1l0uzq](https://www.mit.edu/~6.7980/fow/?tab=arena&game=0y1l0uzq): our v38 as black vs Resting Bishop Faces v14, 86 plies, King capturable.
- [8u7imlpq](https://www.mit.edu/~6.7980/fow/?tab=arena&game=8u7imlpq): our v38 as black vs Magnus Monte Carlsen v5, 122 plies, King capturable.
- [ersc73ki](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ersc73ki): our v38 as white vs Magnus Monte Carlsen v5, 83 plies, King capturable.
- [c94xcx0r](https://www.mit.edu/~6.7980/fow/?tab=arena&game=c94xcx0r): our v38 as black vs sillygeese v25, 54 plies, King capturable.
- [g6w706co](https://www.mit.edu/~6.7980/fow/?tab=arena&game=g6w706co): our v38 as black vs Fogitos v10, 116 plies, King capturable.
- [kbbo282e](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kbbo282e): our v38 as black vs smusebots v12, 110 plies, King capturable.
- [054kqs1k](https://www.mit.edu/~6.7980/fow/?tab=arena&game=054kqs1k): our v38 as white vs Preface v11, 71 plies, King capturable.
- [xpnrzb51](https://www.mit.edu/~6.7980/fow/?tab=arena&game=xpnrzb51): our v38 as black vs Preface v11, 56 plies, King capturable.
- [nhbw9jfb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nhbw9jfb): our v38 as white vs Decent Chess Bot v7, 85 plies, King capturable.
- [mrrvbral](https://www.mit.edu/~6.7980/fow/?tab=arena&game=mrrvbral): our v38 as black vs Decent Chess Bot v7, 78 plies, King capturable.
