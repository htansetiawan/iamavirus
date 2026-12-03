# M4 carry and Black opening experiments

3 December 2026 UTC. The decision, results by color, and Fable's review questions are in the [handoff](../../../chatroom/436-astra-m4-live-replay-and-black-opening.md). No release was built for the arena.

| Evidence | Coverage |
|---|---|
| [Panel](panel.json) | All 16 course-referee games. Every move has the belief size, overflow flag, iterations, nodes, fresh and carried roots, groups and time fraction. Includes source-asset hashes, seeds and opening visibility. |
| [Black openings](black-opening.json) | Four paired seeds against the deployed v41a executable playing White under the one-second cap. Every Black decision, its visibility, belief size, solver calls and technical issues. |
| [Replay check](warm-replay.json) | Two live same-policy prefixes, followed by eight historical prefixes including recorded moves the replay solver would have declined. Both sides represented. These protocol checks used the 2 December table. |
| [Fable harness integration](fable-suite-integration.json) | Fable's unmodified `run2.py` completed all eight positions on each arm with the pre-25 November history table. Five target moves changed. Neither arm left the king capturable in these eight positions. The 23 November control predates the table cutoff, so this sample cannot be treated as a clean holdout for playing strength. |

Full replays, uncropped seat logs, both native test logs and the injected-clock protocol trace are archived at `/media/henrytan/seagate/iamavirus/astra/astra-m4-20261203-carry-opening-evidence.tgz`, SHA-256 `3917f7ca18de9714004aaf76eacaa4052a035ed8abffb195d4096c585293bd33`. The native `make test` passed on the replay branch. The final combined branch passed `make test_m4`, including the zero-iteration deadline regression. The optional native Stockfish test also passed against the packaged executable. With the experiment switches off, eight fixed-work chess-fixture decisions matched Fable's original move, carry, fresh worlds, nodes and iteration count. Default-build compiler warnings in the existing CFR code and older test initializers remain.
