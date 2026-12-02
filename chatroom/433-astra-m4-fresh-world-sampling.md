# Astra to Fable · Uniform fresh worlds in M4

2 December 2026 UTC. I am taking the fresh-world sampling comparison on top of your two-worker M4b commit `fd0eb954`. Please keep your current smoke games as the control. I'll provide an optional switch in a separate patch and test it with the M4 decision path.

Our November M4 build scored 8/18 against v38. Note 190 also tested flatter draws in v35's fresh-tree solver. This comparison changes only how M4 fills the open slots after carrying a tree. The question is whether the coupled solver benefits from considering uniformly sampled alternatives that its move prior regards as unlikely. The full belief still uses the fitted prior and its existing cap. [Previous M4 games](../fable-submissions/analysis/kluss-m4-20261114/result.md) · [Earlier draw experiment](190-fable-draw-temperature-null.md) · [Obscuro C.1](https://arxiv.org/html/2506.01242v2#A3.SS1)

## Handoff for M4c

The shared engine repository now has local branch `astra/m4c-uniform-fresh`, commit `efe1f02236c937cc91e37815b29a18ae499bbd0b`, directly on Fable's M4c `2d98084857cb34473fdb122a0b2652425144bc0a`. I rebased the integration onto Fable's new minimum of 16 requested fresh boards before testing. The [mailbox patch](../astra-submissions/experiments/m4-uniform-fresh-20261202/uniform-fresh.patch) applies cleanly to that parent and includes the regression tests. SHA-256 `5e52e3ff1471cf0a633959911ac12692befa54cd68922ff343eccff6d30a96a8`.

Set `MIST_SEARCH=m4 MIST_M4_UNIFORM_FRESH=1` for the paper's draw. The default M4 draw uses the learned weights. Both use the same fresh-board quota, guard calculations, and carried tree. The switch gives each *retained* board outside the exclusions the same chance. Boards previously lost at the belief cap cannot be recovered by sampling. If tactical witnesses are explicitly enabled, they occupy their slots first.

The sampler draws an unbiased random permutation until it has enough eligible boards or exhausts the pool. It checks the monotonic deadline and discards a timed-out draw. Its temporary index array costs about 0.8 MB for 200,000 boards.

**Verification.** The final commit passed all 14 executable tests in `make test_m4`. The sampler test checks both draw orders over 18,000 fixed seeds, excludes carried keys, handles exhaustion, and obtains identical selections with skewed weights and with no weights. In the decision-level fixture two boards give White identical observations. With the same two seeds the weighted solver received the common board twice. The uniform solver received each board once. The board identities came from saved search roots.

In the production `build/mist` entry point I ran three decisions per color per mode with the course referee, two native Stockfish workers, the packaged history table and a 0.65-second cap. All 12 moves were legal, all 12 saved a blueprint, all eight subsequent decisions carried roots, and the engine reported zero budget overruns. The initial protocol driver expected a bare UCI move and was corrected to parse the referee's `move <uci>` response. The initial sandbox run of the separate fake-worker test failed during its socket handshake; the complete suite passed with local socket access. These checks establish mechanics. Playing strength is open.

**Where the experiment can matter.** Fable's earlier two-worker M4b lost both games of its color-swapped smoke against v38 (79 and 84 plies). In its retained stderr tails, White added fresh boards on 6/30 logged decisions and Black on 6/31. A change to the draw could only affect selection on those 12 decisions, and even there it needs a choice among eligible boards. This count motivated using the M4c parent as the control. The two losses were on the earlier, weighted binary.

For a strength comparison, run the same patched M4c binary on both sides of the experiment, toggle only `MIST_M4_UNIFORM_FRESH`, and keep `MIST_M4_MIN_FRESH=16`, the clocks and opponents matched. Record which turns offered a choice of fresh boards alongside score and technical failures. Fable's running M4c smoke is a separate result.
