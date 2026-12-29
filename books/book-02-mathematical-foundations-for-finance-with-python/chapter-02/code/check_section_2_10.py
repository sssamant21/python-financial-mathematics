"""Chapter 02 Section 2.10 exact exercise acceptance checks."""
from fractions import Fraction as F
from section_2_06 import absolute_band, contains, linear_upper
from section_2_07 import allocation, solve_system
from section_2_08 import residual, scale
from section_2_09 import model, profit, solve_quantity, minimum_quantity, solve_price


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run without -O or -OO so assertions are enabled")
    # E01–E07. Compare the linear coefficients and constants separately.
    assert (3*2-2, -3*5-2*4) == (4, -23)
    assert 3*(2*(-2)-5)-2*((-2)+4) == 4*(-2)-23
    assert 5*(2*5-3) == 3*5+20
    x = F(7, 2)
    assert x != 2 and (x+1)/(x-2) == 3
    assert {r for r in (-7, 7) if r*r == 49} == {-7, 7}
    assert [r for r in (-7, 7) if r >= 0 and r*r == 49] == [7]
    assert 3**2 == 9 and 3**3 == 27
    assert all(q*q-7*q+12 == 0 for q in (3, 4))
    assert 4**2 - 4*1*8 == -16
    # E08–E12. Negate both sides to express E08 as an upper bound.
    upper = linear_upper(coefficient=3, constant=-12, limit=0)
    band = absolute_band(coefficient=1, constant=-100, threshold=5)
    for i in range(-10, 221):
        value = F(i, 2)
        assert contains(upper, value) == (-3*value+12 >= 0)
        assert contains(band, value) == (abs(value-100) <= 5)
    assert solve_system((1, 1, 50), (2, 3, 130))["point"] == (F(20), F(30))
    assert solve_system((1, 1, 10), (2, 2, 20))["kind"] == "line"
    assert solve_system((1, 1, 10), (2, 2, 21))["kind"] == "none"
    result = allocation(budget=100, rate_one=F(4, 100), rate_two=F(6, 100), interest=7)
    assert result["algebraic"]["point"] == (F(-50), F(150))
    assert result["feasible"] == "empty"
    assert -3*4+12 == 0 and -3*5+12 < 0
    assert abs(95-100) == abs(105-100) == 5
    assert 20+30 == 50 and 2*20+3*30 == 130
    assert -50+150 == 100 and F(4,100)*(-50)+F(6,100)*150 == 7
    m = model(price=25, variable_cost=15, fixed_cost=1200)
    assert solve_quantity(m)["quantity"] == 120
    assert solve_quantity(m, 255)["quantity"] == F(291, 2)
    assert solve_quantity(m, 255, whole_units=True)["kind"] == "no_integer_solution"
    assert minimum_quantity(m, 255)["quantity"] == 146
    assert profit(m, 145) < 255 <= profit(m, 146)
    assert solve_price(quantity=150, variable_cost=15, fixed_cost=1200,
                       target_profit=300)["price"] == 25
    assert 12*100-50 == 1150
    # A05–A08. A08 has no per-item cost.
    flat = model(price=15, variable_cost=15, fixed_cost=100)
    assert solve_quantity(flat)["kind"] == "none"
    assert solve_quantity(flat, -100)["kind"] == "all"
    row = (F(2), F(3), F(13))
    assert residual(row, 0, 0) == -13
    assert residual(scale(row, F(1, 1000)), 0, 0) == F(-13, 1000)
    candidates = [i for i in range(-5, 6) if i*(i-2) == 4*(i-2)]
    assert candidates == [2, 4] and [i for i in candidates if i == 4] == [4]
    for units, target, expected in [(0, -50, "all"), (0, 0, "none"),
                                    (2, -51, "outside_domain"), (2, -50, "unique"),
                                    (2, 1, "unique")]:
        answer = solve_price(quantity=units, variable_cost=0, fixed_cost=50,
                             target_profit=target)
        assert answer["kind"] == expected
        if expected == "unique":
            assert answer["price"] >= 0 and answer["price"]*units-50 == target
    # Compare against direct revenue less both costs.
    for units in range(201):
        assert profit(m, units) == 25*units - 15*units - 1200
    case = model(price=18, variable_cost=12, fixed_cost=900)
    profits = [18*i - 12*i - 900 for i in range(201)]
    assert [i for i, amount in enumerate(profits) if amount == 0] == [150]
    assert next(i for i, amount in enumerate(profits) if amount >= 125) == 171
    assert 18*200 - 12*200 - 900 == 300
    assert solve_quantity(case)["quantity"] == 150
    assert minimum_quantity(case, 125)["quantity"] == 171
    assert profit(case, 170) == 120 and profit(case, 171) == 126
    assert solve_price(quantity=200, variable_cost=12, fixed_cost=900,
                       target_profit=300)["price"] == 18
    assert solve_quantity(model(price=18, variable_cost=18, fixed_cost=900))["kind"] == "none"
    print("PASS: Section 2.10 reference checks")


if __name__ == "__main__":
    run()
