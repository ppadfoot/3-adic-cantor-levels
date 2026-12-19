"""Exact finite checks for the repeated-depth argument (Python 3.10+)."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def totals(n, heavy, fork=False):
    """Yield the internal weight sum for every ordered full binary tree.

    With fork=True both children of the root must be internal. The heavier
    share goes to the larger subtree, with ties broken to the left.
    """
    if n == 1:
        yield Q(0)
        return
    minimum = 2 if fork else 1
    for i in range(minimum, n - minimum + 1):
        j = n - i
        share = heavy if i >= j else 1 - heavy
        a = share if i > 1 else 0
        b = 1 - share if j > 1 else 0
        check(a + b <= 1 and 0 <= min(a, b) <= max(a, b) <= heavy, "child weights")
        for left, right in product(totals(i, heavy), totals(j, heavy)):
            yield 1 + a * left + b * right


def separate(x, r, s, w):
    """Verify x**r > w > 1 + x**(-s) by clearing positive powers."""
    check(w > 1 and w**r.denominator < x**r.numerator, f"upper bound on {w}")
    check((w - 1)**s.denominator * x**s.numerator > 1, f"lower bound on {w}")


def next_weight(c):
    return c / 2 + c**2 / 4


def main():
    half, heavy = Q(1, 2), Q(3, 5)
    r4, r5, least = Q(2), Q(9, 4), Q(322, 125)
    check(Counter(totals(4, half, True)) == {r4: 1}, "four leaves")
    check(Counter(totals(5, half, True)) == {r5: 4}, "five leaves")
    check(Counter(totals(6, heavy, True)) == {least: 8, Q(13, 5): 6}, "six leaves")
    print("Internal weight sums verified for 1, 4 and 14 ordered trees.")

    # (1 + sqrt(2))**2 > sqrt(2)**5 reduces to 3 > 2*sqrt(2).
    check(1 - heavy == Q(2, 5) and 9 > 8, "entropy cutoff")
    y = Q("1.415")
    check(y**2 > 2 and (1 + y)**(2 * least.denominator) < 2**least.numerator,
          "entropy slope")

    c1 = next_weight(Q(1))
    c2 = next_weight(c1)
    check((c1, c2) == (Q(3, 4), Q(33, 64)), "initial chain weights")
    # Three distinct arguments certify the quadratic identity summed in S_i.
    for c in (Q(1), c1, c2):
        check(c == 2*(c - next_weight(c)) + c**2 / 2, "chain identity")
    # The two evaluations bounding G(c) at c = 3/4 and c = 1.
    for c, b, w in [(c1, Q("0.48"), Q(37, 24)), (Q(1), Q("0.55"), Q(41, 29))]:
        separate(2, (2 - c) / 2, (2*c + b*c**2) / 2, w)
    check(min((r5 - 2) / c2, half) > Q("0.48"), "small weights")
    check((1 + c1**2) / 2 > Q("0.55"), "initial slope for t >= 2")

    # The defining polynomials increase to the right of sqrt(2).
    def poly(x, j):
        return (x*x - 2) * x**(2*j - 3) - 1

    lo6, lo5, hi5 = Q("1.428"), Q("1.441"), Q("1.442")
    check(lo6**2 > 2 and poly(lo6, 6) < 0, "x_6")
    check(lo6 < lo5 and poly(lo5, 5) < 0 < poly(hi5, 5), "x_5")
    check(1 + r4*c1 == Q(5, 2) and lo6**5 * (lo6 - 1)**2 > 1, "t = 1, i = 0")
    check(lo5**9 * (lo5 - 1)**4 > 1, "five leaves, t = 0")
    separate(lo6, 2 - c1, r5*c1, Q(14, 9))

    # Eight distinct arguments certify the degree-seven identity for x_4.
    for x in range(8):
        check(poly(x, 4) == (x + 1)*(x**3 - x + 1)*(x**3 - x**2 - 1), "x_4")
    check(c1 * hi5**3 * (hi5 - 1) < 1, "four leaves, t = 1")
    check(c2 / c1 == Q(11, 16) and c2 / c1 * hi5 < 1, "induction ratio")
    print("Entropy, chain and root bounds verified by rational arithmetic.")


if __name__ == "__main__":
    main()
