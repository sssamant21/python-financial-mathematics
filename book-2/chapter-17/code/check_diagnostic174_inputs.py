from section_17_04 import optimal_portfolio, kkt_report

s = optimal_portfolio(.5)
assert kkt_report(s)["passes"]
for field, value, error in [
    ("multipliers", [*s["multipliers"], 0], ValueError),
    ("multipliers", [0, 0], ValueError),
    ("weights", [True, 0.], TypeError),
    ("weights", [float("nan"), 0.], ValueError),
    ("lambda", "0", TypeError),
    ("multipliers", [0, False, 0], TypeError),
    ("cap", 1.01, ValueError),
    ("cap", -0.01, ValueError),
]:
    try:
        kkt_report(dict(s, **{field:value}))
    except error:
        continue
    raise AssertionError(f"accepted invalid {field}: {value}")
# Negative candidate weights are mathematically infeasible, not malformed.
assert not kkt_report(dict(s,weights=(-.1,1.1)))["passes"]
print("eight malformed inputs rejected; feasible and infeasible controls classified")
