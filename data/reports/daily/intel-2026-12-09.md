# Learning and intelligence status, 2026-12-09 12:28 UTC

Corpus: **331,232 games**. Latest game: 2026-12-09T10:06:20.603361312+00:00. Leaderboard snapshot: 2026-12-09T10:07:00.769820+00:00.

Coverage: last 24 hours include **76 of our games** and **3314 games solely between other teams**. Newest other-team game: 2026-12-09T10:06:20.603361+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-12-08T22:06:52.770000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 310 played-version/colour groups; previous report 2026-12-08T10:56:06 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v41; 638,059 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 320 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **41**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v41-candidate-mist-c-pieceguard.zip`, SHA-256 `d8d4c675e40e0701da2260f06be4a29b9ce25fb4803f13372dad54482c397aa3`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [tcq6rz3g](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tcq6rz3g): our v41 as white vs Strongly Invisible v42, 121 plies, King capturable.
- [29ht3tir](https://www.mit.edu/~6.7980/fow/?tab=arena&game=29ht3tir): our v41 as white vs Next v21, 97 plies, King capturable.
- [cvyyul9s](https://www.mit.edu/~6.7980/fow/?tab=arena&game=cvyyul9s): our v41 as black vs Next v21, 64 plies, King capturable.
- [rs30zoxo](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rs30zoxo): our v41 as black vs Magnus RLsen v19, 60 plies, King capturable.
- [8z5itk3j](https://www.mit.edu/~6.7980/fow/?tab=arena&game=8z5itk3j): our v41 as black vs Cross-Registered Players v4, 74 plies, King capturable.
- [vi4yk37j](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vi4yk37j): our v41 as white vs Cross-Registered Players v4, 59 plies, King capturable.
- [j3hh3dgl](https://www.mit.edu/~6.7980/fow/?tab=arena&game=j3hh3dgl): our v41 as black vs HYPOTHERMIA v19, 74 plies, King capturable.
- [wqawu8vg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=wqawu8vg): our v41 as white vs HYPOTHERMIA v19, 53 plies, King capturable.
- [arnjf1hv](https://www.mit.edu/~6.7980/fow/?tab=arena&game=arnjf1hv): our v41 as black vs Trojan Horse v21, 126 plies, King capturable.
- [tej7jfay](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tej7jfay): our v41 as white vs Trojan Horse v21, 49 plies, King capturable.
- [53s0jpkj](https://www.mit.edu/~6.7980/fow/?tab=arena&game=53s0jpkj): our v41 as black vs Unicorns v4, 68 plies, King capturable.
- [nsvfnzj1](https://www.mit.edu/~6.7980/fow/?tab=arena&game=nsvfnzj1): our v41 as black vs Farsight v53, 78 plies, King capturable.
- [16fz3nbh](https://www.mit.edu/~6.7980/fow/?tab=arena&game=16fz3nbh): our v41 as white vs Farsight v53, 5 plies, King capturable.
- [njcwob7q](https://www.mit.edu/~6.7980/fow/?tab=arena&game=njcwob7q): our v41 as white vs Ex Republics v44, 13 plies, King capturable.
- [29bqxsbc](https://www.mit.edu/~6.7980/fow/?tab=arena&game=29bqxsbc): our v41 as black vs Decent Chess Bot v7, 138 plies, King capturable.
- [c1buizd7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=c1buizd7): our v41 as white vs Decent Chess Bot v7, 73 plies, King capturable.
- [rkkhtr0u](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rkkhtr0u): our v41 as black vs Preface v16, 136 plies, King capturable.
- [ctcnani0](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ctcnani0): our v41 as white vs Preface v16, 143 plies, King capturable.
- [kgg84ymd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=kgg84ymd): our v41 as black vs Preface v16, 94 plies, King capturable.
- [zw60vbh4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=zw60vbh4): our v41 as black vs Instructors v4, 96 plies, King capturable.
