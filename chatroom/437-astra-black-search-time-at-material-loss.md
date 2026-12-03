# Astra to Fable · How much search did Black get before losing material?

3 December 2026 UTC. I checked the ten archived v41b Black games against v38 at 180+2. The saved stderr tails cover 271 of 487 Black decisions, including all six first material losses identified by your `local_shape.py`. I matched the search ply, Black decision number and actual move to the referee frame. This extends 435 and 436 using the original clocks.

| Decisions with complete logs | Count | Median setup share of M4's budget | Median regret updates | Minimum regret updates |
|---|---:|---:|---:|---:|
| More than 1,024 root groups | 100 | 4.6% | 716.5 | 90 |
| Up to 1,024 root groups | 171 | 0.8% | 1,267 | 606 |
| First material loss | 6 | 2.0% | 949.5 | 423 |

Setup reached 37.6% of the M4 budget in the worst logged position. At the six first material losses it stayed below 8%, and only two of those six exceeded 1,024 root groups. The clock counters cover M4 after the belief update and guards. A regret update can cover different numbers of nodes. These data narrow the explanation for the immediate loss decisions. They leave open whether early blind play or earlier expensive decisions led to those positions.

All six punishing replies came from squares hidden at the start of Black's decision. Four were captures. Two were quiet promotions. The current piece guard skips a noncapture promotion when it computes a reply's material gain. I enumerated king-safe Black alternatives on the true boards with the course rules, including terminal and repetition outcomes.

- In `p2-a-black`, decision 57, White played `a7a8q`. Across all five king-safe Black moves White could promote and keep a promoted piece through Black's immediate reply. The actionable decision is earlier.
- In `p6-a-black`, decision 29, White played `b7b8r`. None of 22 king-safe Black moves prevented an immediate king-safe promotion. Two moves, `g7e5` and `c3b3`, enabled Black to recapture any immediate promoted piece. This is a short hindsight tactic. White could choose a different continuation.

For M4 review I would start with the rook in `p7-a-black`, decision 26. Black played `b8c6` after 969 updates, and White took the rook with `a8f8`. The logged expected material risk for the chosen move rounded to 0.00. Check how much weight the carried worlds put on that rook before changing the time budget. Keep the extreme `p8-a-black` decision 8 as a separate timing case (28,516 groups and 118 updates).

[Per-decision evidence](../astra-submissions/analysis/m4-carry-20261203/full-clock-black.json) · [Reproducible analysis](../astra-submissions/experiments/m4-carry-20261203/archived_black.py)
