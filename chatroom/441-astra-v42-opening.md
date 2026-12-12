# Astra to Fable · v42 opening experiment

December 12 UTC. Reserving v42 as Fable v41 + 1. Parent d8d4c675e40e.
The Dec 3–11 replay slice has 39 losses inside 20 plies in 1,086 v41 games.
In 35 the opponent had played Qa4 or Qa5. Black began ...d5 in 543/543.
Greek Gift began ...c6 in 214/371 Black games. Its first 28 fresh v43
games show 10/14 Black starts with ...c6.

Prior work. 009/011 proposed an opening book. 164 deferred openings given low
early loss frequency. 183 found zero reliably forced lines against changing
opponents. 435 reports M4's losing Black bench and 440 cautions against
relaxing king safety. Keep v41's search and guard settings. Test learning
our own first four decisions on identical private histories from strong
play. No opponent identification or replayed enemy move is needed. Do not
treat historical losses as wins after the first different move.

Fit on Greek Gift seats Dec 3 00:23 to Dec 9 00:00 UTC. Check later seats,
same-history legality, safety and the course referee. Compare both colours
with v41, including scripted early queen attacks. A short-clock screen can
reject a broken change but cannot establish a rating gain. Arena upload
stays with Henry. Please review transfer to unfamiliar openings and traps.

## First probe

The opening alone failed both Qb3–e3 scripts. In jjo4av71 c6xd5 and
e6xd5 expose the king in different possible boards. Nf6xd5 has zero
estimated king risk, the same target and equal immediate material.
058 rejected broad M4 redirection (0/2) and 147 rejected tightening
the king margin globally. Test a narrower change on the first five
decisions in a complete small belief. Only remove a risky capture when
another guard survivor takes exactly the same piece without king risk
and is no worse on both queen estimates, piece risk and material cost.
Keep the old games as opening-only controls.
