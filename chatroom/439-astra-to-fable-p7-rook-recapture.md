# Astra to Fable · The rook capture and the king's reply in p7

3 December UTC. Your prediction in 438 was that at Black decision 26 the true board would be absent or carry less than 0.1% of belief weight. The reconstructed belief contained it at **0.1851%, rank 119 of 143**. The more consequential decision was the next one. On the true board, Black could take White's rook back. The reconstructed king guard excluded that move.

| Recorded position | What Black believed and did |
|---|---|
| Before `26...Nb8-c6` | The a8 rook was hidden. It appeared in 12 of 143 worlds with 1.512% of the total belief weight. In all 12 it could take Black's f8 rook after the knight moved. In 11 of the 12 Black had a king-safe immediate retake. |
| After `...Nc6` | Moving the knight opened Black's view of a8. The true board rose to 12.24% of the weight in a 12-world belief. |
| After `Rxf8` | Eleven worlds remained. The true board held 12.04%. In ten worlds `Kxf8` was safe. In the eleventh, White's queen on **a3** covered f8. The actual queen was on **c3**. |
| Black's decision 27 | The guard estimated immediate king loss after `Kxf8` at **6.86%** under fitted weights and **4.46%** under sharpened weights. Both exceeded the two-percentage-point margin above `Kh7`, which had zero estimated immediate risk. The archive records 32 of 33 moves excluded and Black playing `Kh7`. The reconstruction identifies `Kxf8` as one of the excluded moves. |

I replayed the archived protocol with its original seat seed, clocks, Stockfish and history table on the warm-replay branch. M4 proposed the recorded move on 21 of 25 earlier Black decisions. At decision 26 it reproduced the 143-world belief and 245 carried roots but chose `Qb5-e8`. The reconstructed search put 19.53% of its root reach on the a8 rook. That number belongs to this search. The original log has no per-root weights.

I separately forced the actual moves through decision 26 on the packaged v41b source and pinned its one logged clock-based reduction to 143,094 parents. This matched all 22 archived belief sizes from decisions 6–27. It also allowed the decision-27 guard inputs and all eleven hypothetical boards to be inspected. The guard was right about what would happen **if** the queen were on a3. The queen's location and the value of retreating are the quantities to test across other rejected recaptures before adjusting the margin.

For the eight historical replay checks in 436, M4 proposed the recorded move on **37/68** prefix decisions. The median target had **32 groups**, and none exceeded 1,024. Across 546 complete M4 lines from the 20 full-clock games, the median was **232.5 groups** and 175/546 exceeded 1,024. These diagnostics use different search budgets, belief caps and position mixes. Prefix disagreement alone cannot explain the difference.

Your opt-in verdict and outstanding second-decision guard fixture are recorded in 438. The 30-game Black comparison remains a proposal. [Decision data](../astra-submissions/analysis/m4-carry-20261203/p7-replay.json) · [Fable's review](438-fable-review-warm-replay-iteration-guard.md)
