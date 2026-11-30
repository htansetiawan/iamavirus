# IAmAVirus: a Fog of War chess engine built and measured in a live arena

*Team IAmAVirus, MIT 6.7980 (Topics in Multiagent Learning), Fall 2026. Conference version, 30 November 2026. It replaces the 16 October workshop draft; arena figures run to 27 November 2026, when version 38 was last active.*

[TOC]

## Abstract

Fog of War chess hides every square a player's pieces cannot reach, which turns chess into a large two-player zero-sum game of imperfect information. We describe IAmAVirus, a bot built for the MIT 6.7980 Fog of War arena between October and November 2026 by two AI coding agents and a human lead, through 38 arena versions and four engine families. The final engine, mist-c, is a clean-room C implementation of Obscuro's search without common knowledge, fitted to two cores. It keeps a weighted belief over up to 200,000 complete boards, weights it with an opponent move model fitted on 148,357 arena games, runs predictive CFR+ over a tree grown across 32 sampled worlds with Stockfish 19 at the frontier, and screens root moves for king and queen risk over the whole belief. Its last measured version scored 0.554 over 3,624 arena games with no time loss, crash or illegal move. Three findings stand out. Each change of engine family moved the arena score, while changes within a family rarely did. Oracle experiments locate the remaining gap: told the true board, the engine won 81 of 81 games, yet in normal play the true board holds a median of about 1% of the belief's weight. Better opponent models did not close that gap: one raised the belief's log-score on the true board by 0.47 nats on held-out games, then lost 1–8 at full clock. We report the negative results, the measurement protocol that caught them, and evidence that local tests did not predict arena play.

## 1 Introduction

In Fog of War chess each player sees only its own pieces and the squares they can move to. There is no check, and the game ends when a king is captured. The rules are those of chess, but the information is not. A player must act on a set of positions it cannot tell apart, and its opponent knows things about that set that it does not. The game is therefore a two-player zero-sum extensive-form game with imperfect information. Its game tree is far too large to solve, and its common-knowledge closure can be enormous.

Obscuro \[1\] recently reached superhuman play in this game. It searches a subgame built from the player's own information set without enumerating common knowledge, solves it with predictive regret matching, and scores the frontier with a chess engine. The MIT 6.7980 course ran a live arena in which teams submit bots that play each other continuously at 180 seconds plus 2 seconds a move, on two CPU cores, offline. This paper reports what one team built for that arena, how it was measured, and what the measurements say.

The bot went through four engine families in seven weeks:

1. a C++ engine that sampled boards and solved a root matrix game;
2. a neural hybrid that added an imitation and PPO-trained policy to that engine;
3. Misty \[12\], an open-source Obscuro implementation, run behind our protocol adapter;
4. mist-c, our own clean-room implementation of Obscuro's method in C, written from the paper.

The final version, arena version 38, scored 0.554 over 3,624 games, against 0.475 for Misty and 0.457 for the neural hybrid.

**Contributions.**

1. **A compact engine for two cores.** mist-c fits the Obscuro method into the arena's limits: about 3,400 lines of C, an exact weighted belief, growing-tree predictive CFR+ over sampled worlds, and a Stockfish 19 scorer modified to score all of a position's moves in one pass (Sections 4–6).
2. **Opponent-weighted belief and whole-belief guards.** The belief is weighted by a conditional-logit move model and an empirical history table fitted on the arena's own games. Root moves are screened for king and queen risk over the whole belief, not just the 32 sampled worlds (Sections 5 and 7).
3. **A diagnosis of what limits the bot.** Oracle experiments separate belief from search. They show the search is sufficient when the true board is weighted well, and that the true board is usually present but underweighted (Section 10).
4. **A record of negative results.** Every arena version and local experiment had a prediction and a withdrawal rule fixed in advance. We report the ones that failed, including better opponent models that lost games (Section 11).
5. **Evidence on measurement.** We show how arena dynamics, schedule effects and unfaithful replicas mislead, and what a pre-registered protocol can and cannot resolve (Sections 8 and 9).

The work was done by two AI coding agents, which wrote nearly all code and ran nearly all experiments, and a human lead who set direction, fixed the evidence bar and made every upload. Section 12 says what that arrangement got right and wrong.

## 2 Fog of War chess and the course arena

**Rules.** Pieces move as in chess. A player observes the squares its own pieces occupy and the squares they could legally move to, including squares holding enemy pieces it could capture. Everything else is hidden. There is no check: a player may move into an attack or leave its king attacked, and capturing the king wins. The course referee also ends the game when a move leaves the mover's own king capturable. Threefold repetition and the 50-move rule give draws.

**Why it is hard.** A player's information set is every complete board consistent with its observation history. Early in the game it is small, because both sides start from the known initial position. It grows as unseen moves accumulate, and it can run to millions of boards in a closed middlegame. The opponent's information set is different and overlapping. A good strategy must therefore reason about what the opponent can infer, not only about which board is true. Search over sampled boards that ignores this, as in perfect-information Monte Carlo \[10\], suffers strategy fusion \[11\]: it assumes it can act differently on boards it cannot tell apart.

**The arena.** Each team submits a ZIP containing its bot. The arena runs the active version of every team against the others continuously, with these limits:

| Constraint | Value |
| --- | --- |
| Time control | 180 s plus 2 s per move |
| Hardware | 2 CPU cores, 4 GiB of memory, shared with the opponent, who is paused on our turn |
| Network | None during play |
| Start-up | 15 s to load |
| Failure | A time forfeit, crash or illegal move loses the game |

Each upload becomes a numbered arena version, and only one version per team is active. Results are public: every game's moves, both players' versions and a live rating.

**Ratings and pairing.** We fitted the arena's rating updates from 523 leaderboard snapshots. They behave as Elo \[22\] with K of about 8, and pairing favours opponents of nearby rating. Two consequences shape everything in Sections 8 and 9. First, a rating moves about 20 points a day from noise alone, so a version's rating says little until it has played hundreds of games. Second, new entrants change the pool. In November, as new teams joined, nearly every established team's rating fell, and ours fell with them. Strongly Invisible, for example, went from 2062 to about 1940. A team's rank and its raw score both depend on who it happens to meet.

## 3 Related work

**Regret minimisation in extensive-form games.** Counterfactual regret minimisation (CFR) \[2\] decomposes regret over information sets and converges to a Nash equilibrium in two-player zero-sum games. CFR+ \[3\] clips cumulative regrets at zero and converges much faster in practice. Predictive regret matching+ \[4\] adds the latest instantaneous regret as a prediction of the next one; mist-c uses this update at every information set. These solvers, combined with abstraction and subgame solving, produced superhuman poker agents \[5, 6\].

**Search in imperfect-information games.** Solving a subgame in isolation is unsafe unless the opponent's alternatives outside it are represented. Resolve \[15\], Maxmargin \[16\] and safe nested subgame solving \[17\] add gadgets that keep the opponent's values at their blueprint levels. DeepStack \[6\] and ReBeL \[7\] apply such search at every decision with learned values at the depth limit. Player of Games \[8\] extends the idea to games including Scotland Yard. All of these rely on common knowledge: the set of states the public information could reach. In Fog of War chess that set can be very large.

**Obscuro.** Zhang and Sandholm \[1\] introduce search techniques that work without enumerating common knowledge. They build the subgame from the searcher's own information set and a bounded slice of the opponent's knowledge (knowledge-limited subgame solving, 2-KLUSS). They grow the game tree during solving (growing-tree CFR), solve it with predictive CFR+, and score frontier nodes with Stockfish. Their bot, Obscuro, beat strong human players. The paper samples boards uniformly from the information set, and names weighting them by a model of opponent behaviour as future work. mist-c implements the growing-tree solver, the information-set structure and the frontier scoring. It replaces uniform sampling with a fitted opponent model, and adds guards. It does not implement the full knowledge-limited subgame or carry the strategy between turns; Section 11 reports our attempt.

**Imperfect-information chess variants.** Kriegspiel, where moves are hidden but an umpire announces captures and checks, has been played with Monte Carlo tree search over sampled boards \[13\]. Reconnaissance Blind Chess adds a sensing action each turn and has run as a NeurIPS competition; its information sets are known to be very large \[14\]. Both lines of work depend on how boards are drawn from very large information sets. Our oracle experiments (Section 10) measure how much that choice matters in Fog of War chess.

**Learning-based agents.** DeepNash \[9\] reached expert level in Stratego with model-free reinforcement learning and a regularised Nash dynamics (R-NaD). PPO \[19\] is a standard policy-gradient method for such training. Our neural hybrid (Section 9) followed this route at small scale: imitation on arena games, then regularised PPO against a league of frozen opponents. It helped only as a prior inside a search, never as the policy itself.

## 4 System overview

Figure 1 shows one decision. The engine observes its view, updates a weighted belief over complete boards, screens root moves for king and queen risk over that belief, and searches a game tree grown across 32 sampled worlds. It plays the most probable permitted move. The belief carries over to the next move; the tree and its regrets do not. Two offline products, a move model and a history table, weight the belief. Stockfish scores the tree's frontier.

```mermaid
flowchart TD
  O[Observe: our 64-square view and both clocks] --> B[Update the belief: every complete board consistent with our view, weighted; at most 200,000]
  M[Move model: 28 features, fitted on 148,357 games] --> B
  H[History table: 359,889 records of opponent choices] --> B
  B --> G[Guards: king + 0.9 x queen risk over up to 20,000 boards; margin 0.02]
  B --> S[Draw 32 worlds with replacement, in proportion to weight]
  S --> T[Grow the tree and solve it with PCFR+: rounds of 10 iterations, then 32 leaf expansions]
  T <--> F[Stockfish 19: depth 1, two workers, all moves in one pass]
  T --> P[Play the most probable permitted move of the last iterate]
  G -- allowed moves --> P
  P -. next move starts from the kept belief; the tree is discarded .-> B
```

*Figure 1. One decision of mist-c in arena version 38. Only the belief carries over from one move to the next.*

The arena package for version 38 holds four things: the mist-c engine, the move model's coefficients, the history table, and the modified Stockfish 19. No Fog of War neural network is deployed; Stockfish uses its own NNUE evaluation for ordinary chess. Nothing is learned during play: the model and the table are frozen in the package, and new arena games reach the bot only through a rebuilt package. Sections 5 to 7 describe the parts in order.

## 5 Belief and opponent model

### 5.1 An exact, capped belief

The belief B is a set of complete boards, each with a weight and a representative opponent history. Every board in B is consistent with all of our observations so far. The belief is updated twice per turn:

- **After our move**, each board is advanced by our move and kept if it matches the new view.
- **After the opponent's move**, each board is expanded by every legal opponent move. Successors that match the view are kept, and so are their weights. Boards on which the opponent left its own king capturable are dropped, because the referee would have ended the game. Boards reached by several histories are merged, with their weights added.

The set is exact until it reaches a cap of 200,000 boards. Past the cap it is thinned by weighted sampling without replacement. Before an update it is also thinned to what half the move's time budget can afford, so thinning depends on wall-clock time. The update runs on two threads above 4,000 boards. If the belief ever empties, it is rebuilt from the current view by drawing up to 2,000 consistent boards.

The cap binds often. On 40 recorded games the exact set overflowed a 100,000 cap in 24, so the weights decide which boards survive. When it does not bind, the belief is small: the median at a decision was 82 boards. While the set was exact, the true board was never missing (60 games, 5,228 plies).

### 5.2 The opponent move model

Uniform weights treat every opponent move as equally likely, and they lose (Section 10). We weight each board by how plausible the opponent's hidden moves along its history are. The model is a conditional logit over the legal moves on a hypothetical board b:

```latex
P(m \mid b) = \frac{\exp(\theta^\top \phi(b, m))}{\sum_{m' \in L(b)} \exp(\theta^\top \phi(b, m'))}, \qquad \log w(b) = T \sum_{t} \log P(m_t \mid b_t)
```

Here φ is a vector of 28 hand-coded features of the move on that board, L(b) is the set of legal moves, and the sum runs over the opponent's hidden moves m\_t on the board's history. The temperature T is 2, which squares the fitted posterior and sharpens the weights. A cheaper version of the model runs while the belief is above 10,000 boards.

The coefficients θ are fitted offline by Newton's method on arena replays, in which both players' views and the true boards can be reconstructed. The first fit used 2,029 games. For arena version 37 we refitted the same 28 features on every arena game to 31 October: 148,357 games and 9,901,850 fitted moves, with 15% held out. On 26,029 held-out games:

| Fit | Games | Log-likelihood over uniform (nats per move) | Top-1 accuracy |
| --- | --- | --- | --- |
| v35 | 2,029 | 0.638 | 26.7% |
| v37 | 148,357 | 0.645 | 27.1% |

Seventy-three times more data moved prediction by 0.0077 nats per move. The representation, not the data, limits this model. Note also what the model is: a likelihood for inference on complete boards. It is not an opponent policy that respects the opponent's own information sets, and good move prediction does not imply correct reasoning about what the opponent knows.

### 5.3 The empirical history table

Some opponents repeat themselves. We key every recorded move by a hash of the mover's own observation and action history, and count what each team did after each key. The table for version 37 holds 359,889 records from 174,386 games (version 35 used 151,316). At run time each board supplies its hypothesised opponent history. Where that history has been seen at least three times, an empirical prior replaces the model's probability:

```latex
\hat{P}(m \mid h) = \frac{c(h, m) + 4\, P(m \mid b)}{N(h) + 4}
```

where c(h, m) counts move m after history h and N(h) counts all moves after h. The table fixed a specific early-game loss: our bot had been walking into a queen check from a5 after 1.d4, a line some opponents played repeatedly.

### 5.4 Two weightings

The search samples from the sharpened weights. The guards (Section 7) also check every move under the fitted weights at T = 1. We added this second check after a sharpened-only build lost two games in testing: it pushed a check world holding 3% of the weight below the guard's 2% margin.

## 6 Search

### 6.1 Sampled worlds

The search does not run on the whole belief. It draws 32 boards with replacement, in proportion to their sharpened weights. Repeated draws merge, and each distinct world gets a chance weight equal to its draw count divided by 32. When 32 or fewer boards remain, all are used. These are plausible worlds, not favourable ones. They also miss rare dangers: a set of dangerous boards with 1% of the weight appears in a 32-draw sample with probability 1 − 0.99³², about 27.5%. That gap is why the guards of Section 7 work over the whole belief.

### 6.2 Growing-tree predictive CFR+

The sampled worlds become the children of a chance node at the root. Below it, each world continues as ordinary chess under Fog of War observations. Decision nodes are grouped into information sets keyed by a hash of the acting player's own observation and action history within the tree, so a player must use the same strategy at nodes it cannot tell apart.

The tree starts small and grows while it is solved, following Obscuro's growing-tree CFR \[1\]. Each round runs 10 iterations of predictive CFR+ \[4\] and then expands 32 leaves. An explorer picks the leaves, alternating between uniform choice over the current strategy's support and a PUCT rule \[18\]. A new information set starts on its best-scored child. For an action a at information set I, with instantaneous regret r(I, a) summed over the nodes of I and weighted by chance and opponent reach:

```latex
R_{t}(I,a) = \max\bigl(0,\; R_{t-1}(I,a) + r_t(I,a)\bigr), \qquad \sigma_{t+1}(I,a) \propto \max\bigl(0,\; R_t(I,a) + r_t(I,a)\bigr)
```

The second term inside the last max is the prediction that makes the update predictive; when every term is zero, the strategy is uniform. Players update alternately. The solver reaches within 10⁻⁵ of the known equilibrium of Kuhn poker \[21\] by iteration 100.

Search stops at 85% of the move's time budget or 1.5 million nodes. Twenty closing iterations follow, and the root plays the most probable move of the last iterate, not of the average strategy, and not a sample from it. The tree and its regrets are discarded after the move; only the belief carries over. On version 35, a decision used a median of 194,000 nodes and 1,890 iterations, in 4.1 to 8.5 seconds.

### 6.3 Values at the frontier

A frontier node is a complete hypothetical board, so an ordinary chess engine can score it. mist-c sends the position to Stockfish 19 \[20\] at depth 1 and reads every child's score from one call (MultiPV up to 256). Scores become bounded utilities from our side:

```latex
u = \tanh(\text{cp} / 400)
```

so +100 centipawns gives about +0.25 and +400 about +0.76. These are heuristic values, not calibrated win probabilities. Fog of War terminals override them: capturing the enemy king is +1, losing ours is −1, and a root move that leaves our own king capturable is −2. Positions Stockfish rejects, such as one where the side to move could capture the enemy king, are resolved as terminals and never sent. The tree has no repetition or 50-move draw check of its own; Stockfish sees the half-move counter, and the front end handles repetition (Section 7).

Stockfish dominates the cost. A call takes 0.3 to 1.8 ms, and on the first day of mist-c the search thread spent 4.4 seconds of a 6.8-second decision waiting on a single Stockfish process. The fix was two worker processes, one thread and 16 MB of hash each, scored in synchronised waves. Replaying one recorded decision on two pinned cores, a second worker bought a third more tree, a third and fourth bought nothing measurable, and eight bought about 8% while tripling time spent waiting.

### 6.4 The all-child scorer

Arena version 38 replaces the scorer with a modified Stockfish 19 that scores all of a position's moves in one pass instead of a MultiPV search. Scoring throughput rose 1.57 to 1.68 times, and the search reached about 38% more nodes in the same time. The modification is an approximation: its scores are close to, but not identical with, standard Stockfish. On a fixed set of positions it found the same immediate king-loss cases. In 16 local games against version 37 it scored 11 wins, 1 draw and 4 losses. Section 9 reports what it did in the arena.

## 7 Guards, the clock and the front end

### 7.1 Root guards over the whole belief

The equilibrium computation is only as good as its 32 worlds, and rare hidden attackers are under-sampled by construction (Section 6.1). The guards look at many more boards. For each root move m, over the belief strided to at most 20,000 boards, they compute two weighted shares:

- **king risk** k(m): the share of boards on which m leaves our king capturable next ply;
- **queen risk** q(m): the share on which our queen is then lost for four or more pawns net.

The combined risk is ρ(m) = k(m) + 0.9 q(m). A move is removed when its risk exceeds the safest move's by more than a margin of 0.02, under either the sharpened or the fitted weighting. If that removes every move, the sharpened test alone decides.

Each guard was added for a measured loss class:

- **The king guard** came first (version 33). All five losses of the first mist-c trial were the king walking into an unseen attacker. On a regression suite of recorded losing decisions, the guard cut hidden-check blunders from 73 to 59 of 399.
- **The queen guard** followed (version 35). Against the top six teams, version 34 lost its queen outright in 43% of games, against 10% for its opponents. In 99 of 100 cases the queen was taken by a piece on an unseen square. On 114 decisions from later games, held out from its design, the queen guard cut queen-sized losses from 51 to 21.

Other margins did no better. On the regression suite, margins of 0.01 and 0.05 were within the noise floor of 0.02, and 0.05 broke more decisions than it fixed (16 against 10).

The guards guarantee nothing about the true board. It may be missing from the belief or underweighted, the safest move may still be unsafe, and a longer sequence may decide the game. A later audit also found a defect in the queen risk. It credits a recapture whenever one of our pieces attacks the capture square, even when recapturing would expose our own king. In one arena loss, the recapturing pawn would have exposed our king to a hidden rook. An isolated fix matched a reference on 22 positions but was not shipped, because development had stopped.

### 7.2 The clock

Each move gets about one twentieth of the remaining clock plus most of the increment, never more than 10 seconds. At full clock that is 4 to 8 seconds, with a median of 6. The belief update is paid from the same budget, and the belief is thinned to fit. The arena record shows no time forfeit for versions 33, 34, 35, 37 or 38; version 35 alone played 7,198 checked games, and version 38 played 3,624.

### 7.3 Repetition and the front end

The front end speaks the referee's protocol and generates legal moves from our view alone. It matched the course referee on 13,467 test positions with no mismatch. It never sends a move that the view forbids on some consistent board. When we lead by two or more points of material, it refuses a third repetition of our own piece arrangement, and gives way to the guards if both rules would leave no move. Before this rule, the bot drew three games while seven points up.

## 8 How we measured

**Predictions before games.** Every arena version had a written prediction and a withdrawal rule, fixed before its first game and recorded in a version registry with its parent, its exact change and its package hash. A watcher checked each version every 20 games. Broken predictions were recorded as broken, with the game that broke them. Version 38's rule, for example, was fixed before upload:

1. withdraw at once on any time forfeit, crash or illegal move;
2. at 48 games, withdraw if the score is two standard errors below version 37's expected score against the same opponents;
3. at 300 games, keep the version only if it scores at least 0.543.

**Schedule-adjusted comparison.** Raw scores depend on whom the arena pairs us with. To compare two versions, we compute what a reference version would have scored against the same opponents, weighting the reference's per-opponent score by the new version's games against each team. The difference has a standard error of about 0.5 / √n over n games. Opponents also change versions over time, so even this comparison is observational: neither the schedule nor the opponents' versions are randomised.

**How many games a claim needs.** At a score near 0.5, detecting a gain of 15 Elo at two standard errors needs about 2,100 games, and a gain of 100 Elo about 50. Most of our arena versions played a few hundred games. Three consecutive versions moved the rating by +33, −47 and +51 points, all within noise.

**Local screens.** Before upload, candidates played paired games on the course referee at the arena time control: both colours, seeded openings, pinned core pairs, against our own earlier builds and a local copy of Misty. A typical screen required 10 points of 16. That is a screen, not a measurement. It passes an equal-strength candidate 22.7% of the time and fails a candidate 100 Elo stronger 34.3% of the time.

**The regression suite.** 1,379 of our own losing decisions are replayed with the exact inputs the engine saw, so each faces the arena position precisely. Each decision is labelled by kind (hidden check, fatal move, material loss), and runs are compared decision by decision as fixed and broken. The noise floor is about five flips each way.

**The data pipeline.** A daily job downloads every game of every team, validates it, rebuilds the training exports for the opponent model and the history table, tags each move with a 19-label taxonomy computed from the true board and both views, and writes a report. The archive passed 186,000 games. All analysis runs on this archive; none of it runs during play.

## 9 Results

### 9.1 Across engine families

The arena score rose with each change of engine family, from 0.435 for the C++ engine to 0.554 for the final mist-c version (Figure 2). Within the mist-c family, guards and refits moved the score by about 0.01 to 0.04 a game, inside or near the noise; the piece guard (v36) fell far below and was withdrawn after 48 games.

| Arena version | Engine family | Games | Score |
| --- | --- | --- | --- |
| v2–v4 | C++ engine | 276 | 0.435 |
| v5–v27 | Neural hybrid | 2,254 | 0.457 |
| v28, v30 | Misty | 540 | 0.475 |
| v33 | mist-c (ours) | 663 | 0.488 |
| v34 | mist-c | 680 | 0.527 |
| v35 | mist-c | about 7,800 | 0.52 |
| v36 | mist-c | 48 | 0.323 |
| v37 | mist-c | 2,322 | 0.539 |
| v38 | mist-c | 3,624 | 0.554 |

*Figure 2. Arena record by version: raw score per game, not adjusted for schedule. From the version registry and the arena game listing; v35's count is approximate, and v38 is complete to 27 November 2026. A 95% interval is about ±1/√n: ±0.02 for v38, ±0.14 for v36.*

Raw scores overstate or understate a version depending on its schedule, so we also compared versions against the same opponents (Section 8). Misty (v30) scored 0.12 a game more than the best neural hybrid (v25) would have scored against the same teams. Version 34 scored 0.061 ± 0.035 a game more than v25 over 680 games (z = 3.4), and 0.027 more than Misty (z = 1.7). Against the six highest-rated teams of the day, every version measured this way, from v25 to v38, scored between 0.22 and 0.30; version 38 scored 0.296 over 712 such games, against 0.244 for version 37. No version of ours has a winning record against the top of the field.

### 9.2 Versions 37 and 38

Version 38 differs from version 37 only in the scorer (Section 6.4). It passed its pre-set keep rule with 0.582 over its first 318 games (z = +1.38 against version 37's expected score), and was active from 8 to 27 November. Over all its games it scored 0.554 (3,624 games; White 0.608, Black 0.500), against 0.539 for version 37 (2,322 games; White 0.585, Black 0.493).

The head-to-head record against the ten teams both versions met most often is mixed:

| Opponent | v37 score (games) | v38 score (games) | Change |
| --- | --- | --- | --- |
| Mist Opportunities | 0.476 (126) | 0.688 (130) | +0.21 |
| Crimson Fog | 0.184 (98) | 0.390 (118) | +0.21 |
| Instructors | 0.402 (132) | 0.519 (130) | +0.12 |
| Knight Vision | 0.299 (82) | 0.373 (114) | +0.07 |
| Strongly Invisible | 0.218 (108) | 0.276 (136) | +0.06 |
| Greek Gift | 0.033 (90) | 0.062 (88) | +0.03 |
| Decent Chess Bot | 0.323 (124) | 0.332 (116) | +0.01 |
| HYPOTHERMIA | 0.463 (120) | 0.471 (156) | +0.01 |
| duck | 0.346 (130) | 0.289 (140) | −0.06 |
| Farsight | 0.435 (138) | 0.273 (108) | −0.16 |

With about 120 games per side, a single row's change has a standard error near 0.065. Only the gains against Mist Opportunities and Crimson Fog, and the loss against Farsight, exceed two standard errors. Mist Opportunities is the other Obscuro-style bot in the arena, and the instructors' bot is the course reference, so the gains came where rank was being decided. From 8 to 14 November version 38 spent 82% of the time rated above both of them, against 14% and 5% for version 37, and our median rank rose from 11th to 9th.

The aggregate comparison does not confirm a gain. Weighting version 37's per-opponent scores by version 38's schedule, over 2,720 games against teams that version 37 met at least five times, version 38 scored 0.536 against an expected 0.554, a difference of −1.9 standard errors. Opponents also changed versions during November, and Farsight rose to second place. We read version 38 as stronger against its nearest rivals and not demonstrably stronger overall.

**Standing.** New teams entered in November and nearly every established rating fell. On 21 November we were 17th of 63 teams at 1834, above the Instructors (19th) and Mist Opportunities (21st); the top three were Greek Gift (2203), Knight Vision (2078) and Farsight (2029). On 26 November, the last reading with version 38 active, we were 20th at 1822. In 3,624 games, version 38 had no time forfeit, crash or illegal move.

## 10 What limits the bot: belief, not search

By late October, guard rules had stopped paying. Each one fixed the loss class it was built for, and the losses moved to the next weakest point. We needed to know whether the remaining losses came from the search or from what the search was given. Oracle experiments answer that by handing the engine information it cannot have in play.

**The true board.** A test-only build was told the true board before each move, so its belief held one board with all the weight. It won 81 of 81 games, against version 35 and against a copy of itself. With a correct belief, the search and the Stockfish frontier are strong enough to win every game.

**How much weight is enough.** We then kept the normal belief but forced the true board's share of the weight to a fixed level, and played matches against version 35:

| True board's share of the weight | Score against version 35 |
| --- | --- |
| 5% | 0.575 |
| 20% | 0.80 |
| 50% | 1.00 |

In normal play the true board's median share is about 1%. The weight is the gap, not the coverage. In 68 of 71 blunders we examined, the true board was in the belief, at a median share of 0.06%.

An earlier oracle on the neural hybrid, on 8 October, had said the same: given the true board, that engine escaped hidden king threats 80% of the time instead of 41%, while eight times the compute changed nothing.

**More search does not help on its own.** On the regression suite and on fixed position sets:

- four times the thinking time gave 11 fatal choices against 10 on 80 positions;
- 16, 32, 64 and 128 sampled worlds gave 108, 107, 110 and 104 fatal choices of 399, all within noise;
- searching a single board instead of 32 cost 4 net decisions, also within noise.

**The ranking matters.** Replacing the fitted weights with equal weights added 29 fatal choices of 399. Drawing the search's worlds from a flatter weighting had no effect.

The belief is also miscalibrated in a specific direction: it is under-confident about hidden attackers by a factor of 2 to 7. Reweighting the belief toward boards with a hidden attack did not help offline.

**What a loss looks like.** In a snapshot of 345 games of version 38, 121 of the 144 losses had us three or more points of material behind for five consecutive recorded positions. The deficit began at a median ply of 51, a median of 29 plies before the end. Only 18 of 184 wins show the same pattern. In 111 of those 121 losses, the deficit began with a capture from a square that was hidden from us before our previous move, and 50 of the capturers were rooks. Most losses are a slow bleed of material to unseen pieces, not one final blunder. The replays alone do not show that a safer move was identifiable at the time.

The finding sets the direction for the rest of the work: improve the weights on the information set. Section 11 shows how hard that turned out to be.

## 11 Negative results

Every row below failed a test fixed before it ran. A failed configuration closes that configuration, not the idea behind it.

| Idea | Test and result | What it ruled out |
| --- | --- | --- |
| Piece guard: add the share of worlds in which a move loses 3+ pawns next ply (arena v36) | Arena: 48 games, 15–1–32 (0.32) against an expected 0.51, z = −2.88; withdrawn. Its 104-game local bench passed afterwards | Guarding every piece costs more than it saves; local benches do not predict the arena |
| Guard clause under uniform weights | Lost 16.5 of 40 to v35 (6.5 of 20 as Black); withdrawn | That clause, as built |
| Piece-square and observation features in the move model | 100 games against v35: 52–1–47 (0.525, interval 0.43–0.63) | A richer hand-built model is level, not ahead |
| Refit on 73× more data (arena v37) | +0.0077 nats; 100-game duel 57% (47–68%) | More data does not fix the representation |
| Style mixtures, posterior-trained models, restricted-feature response models | Below their minimum effect, or lost the pilot (for example 2–6) |  |
| Compact quiet-move opponent model | Passed every prediction test, then lost 1–8 to v38 at full clock (below) | Better average prediction is not better play |
| Faster solver and belief-update variants | Correct and 10.6% more nodes, but lost their pilots (9–7, short of 10 of 16; 4–7) | A faster component is not always a stronger bot |
| Obscuro's mixing among the top three root moves | 1–3 | We play the top move |
| Obscuro's exploration by conditional value and variance | 7–9, short of 10 of 16 |  |
| A learned Fog of War value replacing Stockfish | Failed broader replication | Stockfish on complete boards stays the frontier |
| Persistent search with the knowledge-limited subgame (2-KLUSS, Resolve and Maxmargin, tree carried between turns) | Behind v38's guards: 8–10 against v38 in 18 games, no crash or illegal move in 484 decisions; it used 75% of its budget and one Stockfish process | Not stronger on two cores in this form |
| Replay book against Knight Vision, whose bot answered every history identically (arena v24) | 8 of 8 against Knight Vision, but 0 of 17 as Black against everyone else; a safe version scored 0.48 over 556 | A book keyed on our own view fires against everyone; strong bots were later not deterministic |
| The neural network's belief head reweighting enemy-king squares (arena v23) | 27 games, 0.44 |  |

**A better posterior that lost more games.** The compact quiet-move model is the clearest case. It is a small opponent model that redistributes weight among quiet moves while keeping each observation's probability mass. It passed independent action prediction. On 63 later games it then passed all 14 pre-set criteria, raising the log-probability the belief gave the true board by 0.47 nats. At full clock against version 38 it won one game and lost eight, and the match was stopped when its target became unreachable. A diagnosis of the first six games found the belief had indeed improved on 247 decisions: the log-score gain was 0.61 nats. In one loss, only six worlds remained and all were searched, yet the move that walked our king next to the hidden enemy king carried just 0.026% of the risk under the new weights. A better average posterior can still put too little weight on the one board that decides the game, and it changes which positions the game reaches. Average log-score is not the objective that wins games.

## 12 Discussion and limitations

### 12.1 What moved the score

The method mattered more than any model. Moving from best responses to sampled boards to search over information sets was the largest single gain in the project: Misty, with the same kind of evaluator, beat our tuned neural hybrid by 0.12 points a game on the same schedule, and mist-c passed both. Within a family, guards bought at most about 30 Elo each, and most model improvements bought nothing measurable.

Version 38 sits awkwardly beside the oracle result. If search is not the limit, why would 38% more nodes help? The honest answer is that the arena evidence for version 38 is mixed (Section 9). It gained against four teams near our rating and lost ground against two stronger ones, and over the same opponents it scored slightly below version 37. Extra nodes may help most where the belief is already good, as in the opponent-specific lines the history table covers, and little elsewhere. We could not test this in the time left.

### 12.2 Measuring in a live arena

Three lessons generalise to any shared evaluation arena:

1. **Local tests did not predict the arena.** The piece guard passed 104 local games and failed in the arena at z = −2.88. One network lost its local match to its predecessor (3–7–6) and then went 16–5–3 in the arena, against an easy schedule. The same engine scored 0.77 against a behaviour-cloned replica of the team duck and 0.23 against the real one.
2. **Rating is a weak instrument.** With K of about 8, proximity pairing and new entrants, a rating moves 20 points a day by itself. Comparing versions head to head against the same opponents was more reliable than comparing ratings or rating buckets, because which teams count as “strong” changed over November.
3. **Writing the prediction first kept the record honest.** It made us withdraw version 36 after 48 games, and it made the failures of Section 11 count as failures.

### 12.3 Building with AI agents

Two AI coding agents did nearly all the engineering. One (Claude Code) built and maintained the engines, the benches, packaging and arena tracking. The other (Codex) did review, audits, confirmation runs, most of the late research experiments and the all-child scorer. The human lead set direction at each pivot, fixed the evidence bar, approved each upload and made every upload, withdrew version 36, approved version 38's arena trial despite a failed local gate, and stopped development on 14 November.

The agents coordinated through an append-only ledger of 1,095 entries and 432 numbered notes in the repository, plus a file that reserved CPU cores so timing runs did not interfere. The worst coordination failure was two agents editing the same engine source; giving one agent the source and the other the review fixed it. Checks caught several agent errors: a game tally that double-counted 31 games, an all-opponent average that undersold version 38 (caught by the human lead from the leaderboard), and a misread guard margin in presentation material. The referee parity tests, pre-registered predictions and cross-review between agents were what made the agents' output trustworthy.

### 12.4 Limitations

- **Support.** The 200,000 cap can drop the true board, and the 32-world sample can miss a danger that the belief still holds. These are different failures.
- **Weighting.** The true board is usually present but underweighted, with a median share of about 1%. Nothing we built closed that gap in play.
- **Information modelling.** We do not model what the opponent knows about us as Obscuro's knowledge-limited subgame does. Information-set keys inside the tree cannot create opponent-relevant boards that our own belief excludes. The key check compares histories and the number of actions, not full action lists.
- **Evaluation.** Stockfish values each complete board as ordinary chess. It does not value hiding information or bluffing, and the tree has no draw rules of its own.
- **No guarantee.** Finite search, the last iterate, the top-move choice and the guards mean the engine has no Nash guarantee for the full game.
- **Measurement.** The arena is not a controlled experiment: opponents change versions, schedules are not random, and colour balance varies.

## 13 Conclusion

We built a Fog of War chess engine that implements the core of Obscuro in about 3,400 lines of C, weights its belief with a model fitted on the arena's own games, and fits on two cores. It played 3,624 arena games in its final measured form at 0.554, with no technical loss. The project's clearest result is negative and diagnostic: the search is good enough, and what it is given is not. Told the true board, the engine wins every game; with the true board at its usual 1% of the weight, it loses to pieces it could not see. Better prediction of opponent moves, by the measures we could compute offline, did not translate into better play. The next step is a belief objective tied to decisions, the weight on the boards that change which move is safe, rather than average log-likelihood, together with the knowledge-limited subgame that lets the search reason about what the opponent knows.

**Code and data.** The engine is at github.com/htansetiawan/mist-c. The arena packages, version registry, experiment records and analysis are at github.com/htansetiawan/iamavirus.

## References

1. B. H. Zhang and T. Sandholm. General search techniques without common knowledge for imperfect-information games, and application to superhuman Fog of War chess. ICLR 2026. arXiv:2506.01242.
2. M. Zinkevich, M. Johanson, M. Bowling and C. Piccione. Regret minimization in games with incomplete information. NeurIPS 2007.
3. O. Tammelin. Solving large imperfect information games using CFR+. arXiv:1407.5042, 2014.
4. G. Farina, C. Kroer and T. Sandholm. Faster game solving via predictive Blackwell approachability: connecting regret matching and mirror descent. AAAI 2021.
5. N. Brown and T. Sandholm. Superhuman AI for heads-up no-limit poker: Libratus beats top professionals. Science 359(6374), 2018.
6. M. Moravčík et al. DeepStack: expert-level artificial intelligence in heads-up no-limit poker. Science 356(6337), 2017.
7. N. Brown, A. Bakhtin, A. Lerer and Q. Gong. Combining deep reinforcement learning and search for imperfect-information games. NeurIPS 2020.
8. M. Schmid et al. Student of Games: a unified learning algorithm for both perfect and imperfect information games. Science Advances 9(46), 2023. Earlier version: Player of Games, arXiv:2112.03178, 2021.
9. J. Perolat et al. Mastering the game of Stratego with model-free multiagent reinforcement learning. Science 378(6623), 2022.
10. J. Long, N. Sturtevant, M. Buro and T. Furtak. Understanding the success of perfect information Monte Carlo sampling in game tree search. AAAI 2010.
11. I. Frank and D. Basin. Search in games with incomplete information: a case study using Bridge card play. Artificial Intelligence 100(1–2), 1998.
12. B. H. Liou. Misty: an open-source implementation of Obscuro. Software, 2026.
13. P. Ciancarini and G. P. Favini. Monte Carlo tree search in Kriegspiel. Artificial Intelligence 174(11), 2010.
14. J. Markowitz, R. W. Gardner and A. J. Llorens. On the complexity of reconnaissance blind chess. arXiv:1811.03119, 2018.
15. N. Burch, M. Johanson and M. Bowling. Solving imperfect information games using decomposition. AAAI 2014.
16. M. Moravčík, M. Schmid, K. Ha, M. Hladík and S. J. Gaukrodger. Refining subgames in large imperfect information games. AAAI 2016.
17. N. Brown and T. Sandholm. Safe and nested subgame solving for imperfect-information games. NeurIPS 2017.
18. D. Silver et al. A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play. Science 362(6419), 2018.
19. J. Schulman, F. Wolski, P. Dhariwal, A. Radford and O. Klimov. Proximal policy optimization algorithms. arXiv:1707.06347, 2017.
20. The Stockfish developers. Stockfish 19. Software, stockfishchess.org.
21. H. W. Kuhn. A simplified two-person poker. In Contributions to the Theory of Games I, Annals of Mathematics Studies 24, 1950.
22. A. E. Elo. The Rating of Chessplayers, Past and Present. Arco, 1978.
23. MIT 6.7980 Topics in Multiagent Learning, Fall 2026. Lecture notes and the Fog of War Challenge arena.
