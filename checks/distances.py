"""Exact small tests of weighted distance bounds and strictness (Python 3.10+)."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod


LIMIT, LENGTH = 7, 16
ACTIVITIES = (Q(1, 2), Q(1), Q(2))


def coefficients(D):
    """Enumerate independent words, newest bit first in the integer mask."""
    forbidden = sum(1 << (d - 1) for d in D)
    words = [0]
    for _ in range(LENGTH):
        words = [2*x for x in words] + [2*x + 1 for x in words if not x & forbidden]
        yield Counter(x.bit_count() for x in words)


@cache
def extremal(k, w, n, odd):
    """Partition function in one residue class for either extremal family."""
    if not odd:
        if n <= 0:
            return 1
        return extremal(k, w, n-1, False) + w * extremal(k, w, n-k-1, False)
    if n <= 2*k:
        # All occupied sites must have the same parity.
        return (1+w)**(n//2) + (1+w)**((n+1)//2) - 1
    return (1+w) * extremal(k, w, n-2, True) + w * extremal(k, w, n-2*k-1, True)


def bracket(f, w):
    lo, hi = Q(1), 1+w
    for _ in range(48):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    if not f(lo) < 0 <= f(hi):
        raise ArithmeticError("Root bracket failed")
    return lo, hi


def bounds(k, w):
    _, r_hi = bracket(lambda z: z**k * (z-1) - w, w)
    x_lo, x_hi = bracket(lambda z: (z*z - 1 - w) * z**(2*k-1) - w, w)
    # a_{j+1} = x^2 - w/P_j increases with x and P_j = a_0 ... a_j.
    low, high = [Q(1)], [Q(1)]
    for _ in range(2*k):
        low.append(x_lo**2 - w / prod(low))
        high.append(x_hi**2 - w / prod(high))
    if not (1 < low[1] and low[-1] <= 1+w <= high[-1]):
        raise ArithmeticError(f"Weight bracket failed for {k=}, {w=}")
    return r_hi, x_lo, low, high


def main():
    cases = deficits = 0
    for k in range(1, LIMIT + 1):
        roots = {w: bounds(k, w) for w in ACTIVITIES}
        for D in combinations(range(1, LIMIT + 1), k):
            step = D[0]
            ordinary = all(d == (i+1)*step for i, d in enumerate(D))
            odd = all(d == (2*i+1)*step for i, d in enumerate(D))
            S = tuple(-d for d in reversed(D)) + D
            T = [{s-u for u in S[:j]} for j, s in enumerate(S)]
            witness = T[-2] - T[-1]
            if (not witness) != odd:
                raise ArithmeticError(f"Progression test failed for {D=}")
            counts = list(coefficients(D))
            for w, (r_hi, x_lo, low, high) in roots.items():
                if witness:
                    # A single past 1 at this lag blocks m-2 but leaves m-1 active.
                    lag = min(witness)
                    active = [j for j, past in enumerate(T) if lag not in past]
                    parent = x_lo**2 * prod(low[j] for j in active)
                    children = w + prod(high[j+1] for j in active)
                    if parent <= children:
                        raise ArithmeticError(f"No strict deficit for {D=}, {w=}")
                    deficits += 1
                for n, coeff in enumerate(counts, 1):
                    z = sum(c * w**i for i, c in coeff.items())
                    if not r_hi**n <= z <= (1+w)**D[-1] * x_lo**n:
                        raise ArithmeticError(f"Bound failed for {D=}, {n=}, {w=}")
                    for use_odd, applies in ((False, ordinary), (True, odd)):
                        if applies:
                            sizes = (len(range(i, n, step)) for i in range(step))
                            if z != prod(extremal(k, w, h, use_odd) for h in sizes):
                                raise ArithmeticError(f"Recurrence failed for {D=}, {n=}, {w=}")
                    cases += 1
    print(f"Verified {cases} weighted counts and {deficits} strict one-step deficits.")


if __name__ == "__main__":
    main()
