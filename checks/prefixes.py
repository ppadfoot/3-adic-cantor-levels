"""Independent finite tests for affine prefix counts and exact examples."""
from itertools import combinations, product
from random import Random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def valuation(t):
    if not t:
        raise ValueError("the multipliers must be distinct")
    d = 0
    while t % 3 == 0:
        t //= 3
        d += 1
    return d


def clean(n):
    return [sum(c * 3**j for j, c in enumerate(bits))
            for bits in product((0, 1), repeat=n)]


def avoiding(n, distances):
    return sum(all((a & (a >> d)) == 0 for d in distances)
               for a in range(1 << n))


def check_affine():
    random = Random(20261219)
    tested = 0
    families = [
        (1, 4, 7), (1, 4, 10, 13), (1, 4, 10, 13, 28),
        (1, 4, 10, 13, 28, 31), (1, 4, 28, 244),
        (1, 4, 28, 244, 2188), (1, 4, 256), (4, 13, 31, 40),
    ]
    for n in range(1, 11):
        mod = 3**n
        digits = clean(n)
        solutions = set(digits)
        random_families = [tuple(random.sample(range(1, 300, 3), 2 + i % 7))
                           for i in range(24)]
        for M in families + random_families:
            D = {valuation(a-b) for a, b in combinations(M, 2)}
            I = avoiding(n, D)
            inv = pow(M[0], -1, mod)
            # Plant one admissible input, so none of the affine tests is vacuous.
            for i in range(6):
                x = random.randrange(mod)
                t = ([(random.choice(digits)-a*x) % mod for a in M]
                     if i else [0]*len(M))
                candidates = [((z-t[0])*inv) % mod for z in digits]
                count = sum(all((a*u+b) % mod in solutions
                                for a, b in zip(M, t)) for u in candidates)
                require(1 <= count <= I, (n, M, t, count, I))
                tested += 1
    print(f"Affine prefix and independent-set comparisons: {tested}.")


def exact_examples():
    tested = 0
    for n in range(1, 13):
        digits = clean(n)
        target = set(digits)
        for k in range(1, 6):
            for a in (1, 2, 3):
                D = {a*(2*j+1) for j in range(k)}
                M = {1+3**d for d in D}
                count = sum(all((m*x) % 3**n in target for m in M) for x in digits)
                require(count == avoiding(n, D), ("odd progression", n, k, a))
                tested += 1
        for h in range(1, 5):
            M = [1 + 3*z for z in clean(h)]
            count = sum(all((m*x) % 3**n in target for m in M) for x in digits)
            require(count == avoiding(n, range(1, h+1)), ("complete tree", n, h))
            tested += 1
    print(f"Exact examples with odd progressions or complete trees: {tested}.")


if __name__ == "__main__":
    check_affine()
    exact_examples()
