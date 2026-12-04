"""Check first-hit classifications on the Section 2.12 listing with local inputs."""
from pathlib import Path
from decimal import Decimal
import runpy

source = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                            "f32-result-roundtrip/review.py"))["source_rows"]
# With zero growth the balance at year n is 100+10n. The listing stops
# at first hit or the twelve-year horizon; the early threshold remains 10.
for goal, year, balance, label in [
    (100, 0, 100, "Target already reached"),
    (195, 10, 200, "Target reached within 10 years"),
    (205, 11, 210, "Target reached after 10 years"),
    (221, None, 220, "Target not reached"),
]:
    row, = source(dict(initial_investment=Decimal(100), annual_contribution=Decimal(10),
                       target_balance=Decimal(goal), maximum_years=12, return_scenarios=[Decimal(0)]))
    assert (row["target_year"], row["ending_balance"], row["outcome"]) == (year, balance, label)
print("Four independently derived year/balance/label triples matched")
