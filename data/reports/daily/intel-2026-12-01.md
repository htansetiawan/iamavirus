# Learning and intelligence status, 2026-12-01 12:32 UTC

Corpus: **303,665 games**. Latest game: 2026-12-01T10:12:45.651610942+00:00. Leaderboard snapshot: 2026-12-01T10:12:53.742804+00:00.

Coverage: last 24 hours include **128 of our games** and **3477 games solely between other teams**. Newest other-team game: 2026-12-01T10:12:45.651610+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-11-29T15:11:57.480000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 240 played-version/colour groups; previous report 2026-11-30T12:02:04 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v38; 359,889 records; release-map hash checked | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 400 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **38**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

Active archive: `iamavirus-v38-mist-c-allchildren.zip`, SHA-256 `ba6610f299c1589118ae335f3c46fbff802bf158456db9260ac911dce0d4f69f`. Its hash matches the shared release map; model-member and history-table hashes are in the JSON. The public API identifies the active version but cannot verify uploaded ZIP bytes.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [xnleihh3](https://www.mit.edu/~6.7980/fow/?tab=arena&game=xnleihh3): our v38 as white vs IGM v3, 101 plies, King capturable.
- [ixhd4iop](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ixhd4iop): our v38 as white vs Fogbreakers v25, 63 plies, King capturable.
- [lyv6smee](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lyv6smee): our v38 as black vs Preface v11, 148 plies, King capturable.
- [hm8k9po9](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hm8k9po9): our v38 as white vs Cross-Registered Players v2, 141 plies, King capturable.
- [bg76d96p](https://www.mit.edu/~6.7980/fow/?tab=arena&game=bg76d96p): our v38 as white vs Preface v11, 85 plies, King capturable.
- [6xc2ext7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=6xc2ext7): our v38 as black vs Cross-Registered Players v2, 92 plies, King capturable.
- [yheci269](https://www.mit.edu/~6.7980/fow/?tab=arena&game=yheci269): our v38 as white vs Cranberry Lemon v15, 171 plies, King capturable.
- [tmv9e107](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tmv9e107): our v38 as black vs Cranberry Lemon v15, 78 plies, King capturable.
- [9dl4s7l4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=9dl4s7l4): our v38 as black vs Resting Bishop Faces v13, 144 plies, King capturable.
- [6zfbgm76](https://www.mit.edu/~6.7980/fow/?tab=arena&game=6zfbgm76): our v38 as white vs duck v20, 69 plies, King capturable.
- [5x20d66w](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5x20d66w): our v38 as black vs duck v20, 60 plies, King capturable.
- [njah2mzx](https://www.mit.edu/~6.7980/fow/?tab=arena&game=njah2mzx): our v38 as black vs Magnus RLsen v2, 50 plies, King capturable.
- [f9jn8u40](https://www.mit.edu/~6.7980/fow/?tab=arena&game=f9jn8u40): our v38 as black vs fog remover v6, 66 plies, King capturable.
- [xp82t4nj](https://www.mit.edu/~6.7980/fow/?tab=arena&game=xp82t4nj): our v38 as black vs Resting Bishop Faces v13, 62 plies, King capturable.
- [2rp86a4j](https://www.mit.edu/~6.7980/fow/?tab=arena&game=2rp86a4j): our v38 as black vs Gravel Road v18, 72 plies, King capturable.
- [t0x91yzn](https://www.mit.edu/~6.7980/fow/?tab=arena&game=t0x91yzn): our v38 as black vs Fogitos v10, 148 plies, King capturable.
- [mie4dtfu](https://www.mit.edu/~6.7980/fow/?tab=arena&game=mie4dtfu): our v38 as white vs Fogitos v10, 95 plies, King capturable.
- [a52pp85d](https://www.mit.edu/~6.7980/fow/?tab=arena&game=a52pp85d): our v38 as white vs Magnus Monte Carlsen v5, 55 plies, King capturable.
- [t31ytbrd](https://www.mit.edu/~6.7980/fow/?tab=arena&game=t31ytbrd): our v38 as black vs Magnus Monte Carlsen v5, 96 plies, King capturable.
- [7b1zzt5c](https://www.mit.edu/~6.7980/fow/?tab=arena&game=7b1zzt5c): our v38 as black vs duck v20, 114 plies, King capturable.
