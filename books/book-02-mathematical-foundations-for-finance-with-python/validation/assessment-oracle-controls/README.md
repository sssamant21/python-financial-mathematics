# Exercises 48–51: which checks detect which mistakes?

Source pin: 1aba0403a5097e3e9068f2e4b590424e3a7fca85. Run `python -B review.py` in this folder. For one year at a continuous rate of ln(2), the discount factor is 1/2, so 100 is worth 50. At zero rate the account benchmark is 1000 + 3 × 200 = 1600. Neither expectation uses the implementation under test.

Compare a single payment of 100 with payments of 125 and −25 at **the same date**, with the same deterministic rate and no per-payment charge. The real implementation passes both the split and the 50-unit benchmark. An always-zero implementation and one that ignores dates both pass the split but fail the benchmark. Subtracting one currency unit per payment fails both. These three variants are deliberate local controls, not chapter defects.

For the illustrative currency comparison, the absolute floor is 1e-9 currency units and the relative tolerance is 1e-12 (dimensionless). Near zero, 5e-10 is accepted and 2e-9 rejected. At a billion units the relative allowance is about 0.001 currency units: differences of 0.0005 and 0.002 lie on opposite sides. The exercise supplies no universal materiality threshold. The 12 native reference tests ran separately; no independent review or release approval is implied.
