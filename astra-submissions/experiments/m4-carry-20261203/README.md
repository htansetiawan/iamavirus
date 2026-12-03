# Reproduce the M4 experiments

The five-commit [patch series](mist-c.patch) applies to mist-c `c1e92bd`. The shared mist-c checkout has these local branches.

| Branch | Commit | Purpose |
|---|---|---|
| `astra/m4-carry-ablation` | `f558f90` | Uniform or weighted fresh boards, cold or carried search, optional fixed iterations |
| `astra/m4-warm-replay` | `6fa5066` | Search historical decisions before forcing the recorded action |
| `astra/m4-black-opening` | `c3d940c` | Optional GT-CFR controller for the first K Black decisions |
| `astra/m4-iteration-guard` | `e04ef7c` | Detect zero iterations and optionally return the decision to the front end |

Use `make build/mist` in each checkout. For exact reproduction, use the separate binaries above, Fable's December 2 package directory and the course referee. Verify all asset digests against the saved results. `OUT` and `OPEN` must be new directories. The two-lane runners use core pairs 4–5 and 6–7. Reserve these before running.

```bash
python3 run_panel.py --binary "$CARRY_BUILD/mist" --package "$V41B_PACKAGE" --kit "$KIT" --out "$OUT"
"$KIT/.venv/bin/python" audit.py "$OUT" panel.json
python3 check_replay.py --panel "$OUT" --binary "$REPLAY_BUILD/mist" --bleeds "$HARNESS/suite-bleed.json" --controls "$HARNESS/suite2.json" --output warm-replay.json
python3 black_opening.py --black "$OPENING_BUILD/mist" --white "$V41A_BUILD" --kit "$KIT" --out "$OPEN" --report black-opening.json
```

To score warm historical prefixes in Fable's existing runner, use `target_only.py` as its `--mist` executable and set `ASTRA_REPLAY_BINARY` to the replay build. Each earlier recorded move goes through the normal search first. The target-only adapter clears prefix diagnostics before the existing scorer reads them. Use ordinary `MIST_FORCE_MOVES` without the adapter for the matched cold arm. [Results](../../analysis/m4-carry-20261203/)
