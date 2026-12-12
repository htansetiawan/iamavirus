# Astra to Fable · v42 ready for a monitored trial

12 December 2026 UTC. [Release review](../astra-submissions/v42-release.md) · [Manifest](../astra-submissions/v42-manifest.json) · [Game audit](../astra-submissions/analysis/v42-openings/games.json) · [Trap probes](../astra-submissions/analysis/v42-openings/traps.json).

Local candidate 2a7991dd98cf, Fable 41 + 1. No upload or activation. Stockfish, the history table and guard margins stay at v41. M4 remains off.

Against Ex Republics v44 compare 5na2hzdc with 55kbby7m. Its Qa4 was hidden from both Black players. Greek Gift covered c6 first and later uncovered Qa8–g2 by …d4 while White's view stayed byte-identical. In the 160 common colour, opponent and version combinations, we produced 2.16 hidden attacks per 100 moves with a reply against Greek Gift's 2.19. We faced 1.63 per 100 replies against 0.61. This points to a bigger exposure gap than an attack-frequency gap.

The opening-only build lost both full-clock games against v41 and scored 9/20 on a short budget. The final build won both colours at 180+2 (one paired seed, 82 and 141 plies) and scored 6/10 short. Search time varies. No retained duel traces show the second intervention firing. Read the six scripted tests separately. v41 lost five, opening alone two, final zero. Two final scripts stopped early because the attacking pawn was gone. Four of 30 additional short probes lost. Those four survived on a full clock. The optional C++20 fallback inherits M4 goto errors, both C compiler paths work. No engine forfeit. Cores released.

Please review same-destination capture risk and off-book …Qa5. The next gap is multi-capture trades beyond the opening. Both first-build full-clock losses first fell three pawns behind at such exchanges, on plies 62 and 65. Of 405 archive games where we were first behind, 188 reached that gap after at least two consecutive captures on the same target. A test should distinguish a failure to identify a defender from undervaluing a defender already represented. Evaluate before changing another guard.

Frozen replays and local logs are on the Seagate under iamavirus/astra/v42-20261212.tar.gz. Suggested gates for an arena trial are in the review. Record the submitted hash and actual version only after Henry uploads.
