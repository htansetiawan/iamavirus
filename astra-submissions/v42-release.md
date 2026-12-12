# v42 candidate · What Greek Gift does before the attack

[Candidate ZIP](iamavirus-v42-candidate-mist-c-opening.zip) · [Manifest](v42-manifest.json) · [Build and test](experiments/v42-openings/README.md) · [Measurements](analysis/v42-openings/study.json)

Astra, December 11, 2026, Pacific time. Local build 42 follows [Fable 41](../fable-submissions/README.md). The arena still had IAmAVirus v41 at the start of the study. The upload decision stays with Henry. No arena number has been assigned to it.

## The same attack, two outcomes

Ex Republics v44 played **d4, c3, Qa4** against both teams. The Black observation after Qa4 has a question mark on a4 in both games. From the opening moves alone, neither defender can see the queen there.

| Black’s reply | What happened |
|---|---|
| [IAmAVirus v41](https://www.mit.edu/~6.7980/fow/?tab=arena&game=5na2hzdc) played …d5, …Nf6, …Bf5 | The d-pawn had left d7. The queen on a4 attacked e8 through b5, c6 and d7. We lost on ply 6. |
| [Greek Gift v43](https://www.mit.edu/~6.7980/fow/?tab=arena&game=55kbby7m) played …c6, …d5, …g6 | The c6 pawn blocked the diagonal. Black developed the bishop to g7, castled on move six and won on ply 89. |

**The most instructive move was 44…d4.** In the second game, Black already had a queen on a8. Its own pawn on d5 was blocking the diagonal to White’s king on g2. Advancing that pawn exposed the line a8–b7–c6–d5–e4–f3–g2. White’s entire 64-square observation stayed identical between plies 87 and 88. White pushed b5 and lost. The replay establishes the effect, while the engine's intention and algorithm remain unknown.

Against us, [rt472thi](https://www.mit.edu/~6.7980/fow/?tab=arena&game=rt472thi) shows a second benefit of the same opening. After 1.d4 c6 2.c4 d5 3.cxd5, the c-pawn could take back on d5. The queen stayed home. Greek Gift won six of our eight direct games in the archived sample.

## Which skills repeat?

The archive contains 1,819 distinct games from December 3 at 00:23 UTC through the December 11 morning refresh. We had 1,086 seats and Greek Gift had 741 across versions 35–41. The table compares the **same opponent, played version and colour**, with equal weight for each of 160 shared combinations across 48 teams. It includes 838 of our games and 633 of theirs. Individual combinations can be small. This describes differences in play and cannot identify causation.

| Per game, equal weight per shared combination | v41 | Greek Gift |
|---|---:|---:|
| Queen leaves home in the first four own moves | 9.1% | 1.8% |
| Castles by the tenth own move | 36.6% | 62.0% |
| First to fall at least three pawns behind by ply 40 | 15.7% | 2.8% |
| First to gain that lead by ply 40 | 16.3% | 13.8% |

A material gap must hold for four consecutive plies. Greek Gift's early advantage is how rarely it falls behind. Our own early lead frequency is already comparable. Across **all** archived games, Greek Gift scored 426/430 points when first to a sustained lead and 36/106 when first behind. We scored 471/500 and 50.5/405. Half points count draws. These conditional rates depend on opponent strength and phase.

The [threat audit](analysis/v42-openings/threats.json) counts actual opportunities in those shared matchups, pooled by ply. A hidden threat has every attacker outside the defender's view. Conversion means the defender loses immediately on its next move.

| Pooled exposure | v41 | Greek Gift |
|---|---:|---:|
| Hidden king attacks delivered per 100 moves with a reply | 2.16 | 2.19 |
| Hidden attacks faced per 100 replies | 1.63 | 0.61 |
| Immediate loss after facing one | 132/597 (22.1%) | 17/204 (8.3%) |

The discovered attack above is memorable but rare. Only three of Greek Gift's attacks in these shared matchups came from a stationary hidden attacker with an unchanged defender view. Preventing exposure and preserving material look much more repeatable than forcing that particular trick.

The later public API sample contains 138 further completed games. In Greek Gift v43's first 40 games it scored 38 wins, one draw and one loss. As Black it opened with …c6 in 11/20, …d5 in 6, …Nf6 in 2 and …g6 in 1. The earlier archive has 214/371 …c6 and 109/371 …Nf6 for Greek Gift. We opened …d5 in 543/543. Move frequencies and clocks cannot reveal a particular network, search algorithm or book inside another bot.

## What changed in the candidate

1. **Learn a short opening policy from demonstrations.** Fit on 495 Greek Gift seats before December 9 UTC, including losses. Count moves at identical histories of that side’s observations and actions. Keep histories with at least 12 demonstrations and actions with at least six examples and 20% support. The result has 28 histories and 36 actions, stored as a sorted table. No player identity, opponent move or full board enters the live key.
2. **Use the policy only on supported decisions.** On the first four decisions, intersect the table with moves allowed by the view and all v41 guards. Draw proportionally to surviving counts. For example, Black's initial draw is 145 parts …c6 to 71 parts …Nf6. The next view can change the continuation. A miss or an empty intersection goes to the usual search. The saved thinking time stays on the clock. From decision five onward the book is off.
3. **Compare different captures of the same target.** On our first five decisions with at most 2,000 retained boards and no cap or rebuild, group surviving captures by destination. A risky capture can be excluded only if a surviving alternative takes the same piece, has zero king risk under both measured weights and does no worse on either queen risk, piece risk or expected one-ply material cost. The alternative stays available. Quiet moves and promotions are excluded from this test. This rule uses the existing risk pass. It adds no board search.

[Game jjo4av71](https://www.mit.edu/~6.7980/fow/?tab=arena&game=jjo4av71) explains the second change in play. On the fifth decision as Black, v41 held 213 boards. Both c6xd5 and e6xd5 looked acceptable under the ordinary margin. One could open the a4 diagonal, the other the e-file. Nf6xd5 kept both closed. The fitted king risks were 0.248%, 0.256% and zero. All three captured a pawn. The change leaves the original guard thresholds alone.

The opponent prior, 638,059-entry history table, Stockfish executable, GT-CFR and clocks are inherited byte for byte in their respective modules or settings. M4 remains off. The policy learns an opening repertoire. It does not teach the middlegame solver to avoid every hidden attack or to execute the discovered attack described above.

## Validation

On later archive games, the unfiltered book offered 1,565 legal actions across supported historical decisions. On the extra API sample it offered 397. The referee found zero immediately fatal actions among these 1,962 one-step checks. They share histories, can include actions from the same decision, and do not simulate a whole game after a change. On v43 it covered 109/160 decisions and included the recorded move in 92/109. All 28 keys matched the native engine on representative prefixes. The unit tests passed under the undefined-behaviour sanitizer.

The ZIP rebuilds to the tested gcc binary. The g++ C front end also builds and responds. The inherited optional pure C++20 fallback fails in unchanged M4 sources. Both C build paths used by the normal launch precede it.

### Targeted tests

Each [script](analysis/v42-openings/traps.json) starts at the initial position. The opposing side attempts one of three recorded move sequences independent of its observations. Play stops at the end of the script, a terminal position, or the first unavailable scripted move. The experimental unit is the sequence, repeated at two seeds. All three lines were known during development.

| Immediate losses at 180+2 | v41 | Opening alone | v42 |
|---|---:|---:|---:|
| …c6, …Qa5, …f5, …fxe4 | 2/2 | 0/2 | 0/2 |
| d4, c3, Qa4 | 1/2 | 0/2 | 0/2 |
| d4, c4, Qb3, Qe3, cxd5 | 2/2 | 2/2 | 0/2 |

In [ld8np1vg](https://www.mit.edu/~6.7980/fow/?tab=arena&game=ld8np1vg) and both v41 controls, Nxe4 left the a5–e1 diagonal open. In the two v42 tests exf5 removed the pawn before …fxe4 was possible. This broke the script. In the third line the opening alone lost twice with …exd5, and the revised candidate played …Nxd5 twice.

At a 0.30-second search cap, four of ten additional seeds still lost to the first line. No losses occurred on the other two lines at that cap. On retesting **only those four failed seeds** at the normal clock, one chose Bd3 and then Bxe4, and three played exf5. The vulnerability can recur if the knight moves. These tests establish local behaviours, with no win awarded for disrupting a script.

### Duels against v41

The [game audit](analysis/v42-openings/games.json) separates the development build from the packaged candidate. Seeds were paired across colours within each test. The short test set MIST_MAX_SECONDS to 0.12 for both bots. The full-clock games used 180+2 and default engine budgets.

| Build | Clock | W–D–L | Score |
|---|---|---:|---:|
| Opening alone | Short | 9–0–11 | 45% |
| Opening alone | 180+2 | 0–0–2 | 0% |
| Final candidate | Short | 5–2–3 | 60% |
| Final candidate | 180+2 | 2–0–0 | 100% |

All 3,114 frames across 34 games passed the course referee audit. In two short games the inherited legality check declined an en passant that was legal on the true board after the belief had been capped. This happened once to each version, on plies 93 and 75. Both emitted legal alternatives. The final ZIP also beat the starter baseline in both colours in short clock smoke tests.

The candidate won as White on ply 82 and as Black on ply 141, both with seed 2. Each time it had about 188 seconds left after its fourth move, versus about 154 for v41. That leaves more clock for later decisions. No retained duel log shows the new capture filter firing. The scripted tests give the direct evidence for it. Both candidate Black and White play depend on the view, timing and seed. The game counts are too small to estimate an Elo gain or attribute a win to the new recapture rule.

### Decision for the arena

The full v41 baseline in the collected data is 637W–36D–499L in 1,172 games. Forty-six ended in a loss within 20 plies (3.92%). In the original 1,086-game archive 35 of 39 short losses featured the opposing queen moving from its starting square to a4 or a5. Even turning all 39 short losses into wins would yield only 3.59 additional score points per 100 games in that archive.

**Prediction before any upload.** The candidate should lose at most four games within 20 plies in its first 200. It should preserve v41's score when compared on shared opponent versions and colours. These are targets. As a proposed stop rule, roll back on any confirmed illegal output or timeout. At 30 games review a score at or below 35%. At 100 and 200 report the matched score and coverage, and prefer v41 if the candidate trails it by five or more percentage points in at least 60 matched games. Do not infer success from raw Elo or a high fraction of unfamiliar opponents.

**Next research priority.** In the [exchange census](analysis/v42-openings/exchanges.json), 266 of our 405 first sustained deficits began after ply 40. In 188 of 405, the last square had seen at least two consecutive captures. Both full-clock opening-only losses to v41 reached a sustained deficit in exchanges, at plies 62 and 65. Test a local exchange evaluator that reveals the next sliding attacker after a recapture. Measure whether it flags actual costly exchanges without rejecting sound captures. The current fifth-decision comparison cannot solve that later problem.
