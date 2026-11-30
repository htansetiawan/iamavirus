# Learning and intelligence status, 2026-11-30 12:08 UTC

Corpus: **299,660 games**. Latest game: 2026-11-30T10:11:08.495488567+00:00. Leaderboard snapshot: 2026-11-30T10:11:46.176277+00:00.

Coverage: last 24 hours include **129 of our games** and **3451 games solely between other teams**. Newest other-team game: 2026-11-30T10:11:08.495488+00:00.

Both feeds have recent records; this freshness check does not establish complete API coverage.

| Feed | Latest evidence | How it reaches the bot |
|---|---|---|
| Replay and training data | Manifest modified 2026-11-29T15:11:57.480000+00:00; move-export metadata in JSON | Training input; no automatic promotion |
| Taxonomy | 220 played-version/colour groups; previous report 2026-11-29T11:59:26 | Diagnosis and case selection; not an input to the live policy or belief |
| Working move model | Declared fit 2026-10-29, 6776 games | Candidate probabilities; requires validation and packaging |
| Active archive's history table | Snapshot v40; mapping unresolved: expected one release-map row for v40; found 0 | Packaged model/table; changes require a new submission |
| Reference history table | Archive v35, 151316 records | Fixed table packaged inside that archive; not updated by replay ingest |
| Frozen regression suite | 1379 decisions; file modified 2026-10-12T00:48:04.508580+00:00 | Fixed comparison set; retain it across experiments |
| Rolling loss index | 388 recent examples, at most 3 per opponent version / our version / colour | Supplement candidates; not replay-tested or a strength estimate |

## Reference versus active version

Snapshot active version: **40**. Reference archive: **v35**. The reference is retained for comparison; it is not the active deployment.

**Mapping update required:** expected one release-map row for v40; found 0.

File modification dates are filesystem freshness, not proof of retraining or dataset coverage. The working model is not necessarily the model in the active archive. Rebuilding inputs does not change the submitted ZIP.

## From taxonomy to a measured change

Select a behaviour by played version and colour, inspect actual replay cases, and measure predicted versus observed risk. Fit a correction using training games, check it on held-out games and the frozen suite plus fresh cases, then test full games. A high exposure or sacrifice rate alone does not imply a bad move; trades and recaptures matter. Taxonomy ranks describe behaviour and can reflect the opponent mix.

## Recent loss examples

The JSON contains the full bounded index. These are game pointers, not newly validated decision tests.

- [gfta8x57](https://www.mit.edu/~6.7980/fow/?tab=arena&game=gfta8x57): our v40 as white vs multiagents in a bar v3, 17 plies, King capturable.
- [tmr9j3c8](https://www.mit.edu/~6.7980/fow/?tab=arena&game=tmr9j3c8): our v40 as black vs Foggy Fischer v15, 108 plies, King capturable.
- [lcdqc4bx](https://www.mit.edu/~6.7980/fow/?tab=arena&game=lcdqc4bx): our v40 as white vs Foggy Fischer v15, 91 plies, King capturable.
- [y0jgrpv4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=y0jgrpv4): our v40 as black vs In Pawn Sight v14, 112 plies, King capturable.
- [f9jo60gh](https://www.mit.edu/~6.7980/fow/?tab=arena&game=f9jo60gh): our v40 as black vs IGM v3, 58 plies, King capturable.
- [l3e0lx7w](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l3e0lx7w): our v40 as black vs RATIRL v3, 112 plies, King capturable.
- [47hea1pr](https://www.mit.edu/~6.7980/fow/?tab=arena&game=47hea1pr): our v40 as black vs Fogitos v10, 70 plies, King capturable.
- [1cao4zar](https://www.mit.edu/~6.7980/fow/?tab=arena&game=1cao4zar): our v40 as white vs duck v18, 115 plies, King capturable.
- [l88z056k](https://www.mit.edu/~6.7980/fow/?tab=arena&game=l88z056k): our v40 as black vs duck v18, 102 plies, King capturable.
- [pjupshsz](https://www.mit.edu/~6.7980/fow/?tab=arena&game=pjupshsz): our v40 as black vs Gravel Road v18, 90 plies, King capturable.
- [2dqoj2r3](https://www.mit.edu/~6.7980/fow/?tab=arena&game=2dqoj2r3): our v40 as black vs TA Baseline S v3, 82 plies, King capturable.
- [t3r5nsxb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=t3r5nsxb): our v40 as white vs TA Baseline S v3, 67 plies, King capturable.
- [pmq2ugpb](https://www.mit.edu/~6.7980/fow/?tab=arena&game=pmq2ugpb): our v40 as white vs IGM v3, 127 plies, King capturable.
- [rh48aqc8](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rh48aqc8): our v40 as white vs sillygeese v22, 95 plies, King capturable.
- [gud0aoz0](https://www.mit.edu/~6.7980/fow/?tab=arena&game=gud0aoz0): our v40 as black vs sillygeese v22, 72 plies, King capturable.
- [6rjs2gl4](https://www.mit.edu/~6.7980/fow/?tab=arena&game=6rjs2gl4): our v40 as white vs HYPOTHERMIA v21, 81 plies, King capturable.
- [hng9wztt](https://www.mit.edu/~6.7980/fow/?tab=arena&game=hng9wztt): our v40 as black vs HYPOTHERMIA v21, 54 plies, King capturable.
- [blzygmcv](https://www.mit.edu/~6.7980/fow/?tab=arena&game=blzygmcv): our v40 as black vs sillygeese v22, 72 plies, King capturable.
- [vju1jco7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=vju1jco7): our v40 as black vs Unicorns v4, 62 plies, King capturable.
- [o0p2nbw7](https://www.mit.edu/~6.7980/fow/?tab=arena&game=o0p2nbw7): our v40 as black vs Team 319 v3, 146 plies, King capturable.
