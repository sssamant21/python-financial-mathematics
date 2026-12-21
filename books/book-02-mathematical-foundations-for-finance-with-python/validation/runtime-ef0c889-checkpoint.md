Source: ef0c8896a95d067c5476a0b7411a6aff7be25167. Compared with de0eaa7a061c0c68a1c8cec08766989beb2ad684 (867 compiled, 435 scripts, 868 required blobs; one dependency pass in a separate checkout). Seven added Python files, including six discovered checkers and one validation runner, and two modified modules. Expected inventory from this delta: 874 Python and 441 discovered scripts. These are inventory counts, not full execution counts.

Pinned change list:

- added chapter-17/code/check_budget_breakpoints.py
- added chapter-17/code/check_diagnostic174_inputs.py
- added chapter-17/code/check_feasible_nonstationary.py
- added chapter-17/code/check_lp_complementarity_display.py
- added chapter-17/code/check_lp_objective_gap_display.py
- added chapter-17/code/check_lp_rounded_vertex.py
- modified chapter-17/code/section_17_04.py
- modified chapter-17/code/section_17_05.py
- added validation/runtime-de0eaa7/replay.py

All six added chapter checks exited zero. To reproduce in the pinned checkout, run from the book directory:

```sh
set -e
python chapter-17/code/check_budget_breakpoints.py
python chapter-17/code/check_diagnostic174_inputs.py
python chapter-17/code/check_feasible_nonstationary.py
python chapter-17/code/check_lp_complementarity_display.py
python chapter-17/code/check_lp_objective_gap_display.py
python chapter-17/code/check_lp_rounded_vertex.py
```

Full refresh due. Git transport with the configured CA required unavailable credentials. Next: reconstruct unchanged blobs using the previous inventory and verify the complete input set before execution; keep any checkout-dependent failure separate.
