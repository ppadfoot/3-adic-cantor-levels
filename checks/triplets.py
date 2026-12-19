"""Small cyclic link graphs and direct sum-free triplet counts, standard library."""
from itertools import combinations
from math import comb


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def trace(p, m):
    # T has rows indexed by the trailing run of zeros, capped at m-1.
    P = [[int(i == j) for j in range(m)] for i in range(m)]
    for _ in range(p):
        P = [[P[0][j] + (1 + (i == m-1))*P[min(i+1, m-1)][j]
              for j in range(m)] for i in range(m)]
    return sum(P[i][i] for i in range(m))


def available(A, p):
    # For every subset B of the field return the number of sites outside A+B.
    full = (1 << p)-1
    shifts = [sum(1 << ((i+a) % p) for a in A) for i in range(p)]
    unions = [0]
    for shift in shifts:
        unions += [b | shift for b in unions]
    return [(full ^ v).bit_count() for v in unions]


def check_links():
    tested = 0
    for p in (5, 7, 11, 13):
        for m in range(2, min(5, p//2)+1):
            ap = {tuple(sorted((b+i*a) % p for i in range(m)))
                  for b in range(p) for a in range(1, p)}
            require(len(ap) == p*(p-1)//2, ("progression count", p, m))
            for A in combinations(range(p), m):
                # Translate representatives to contain zero. This removes
                # redundant tests without assuming anything about dilations.
                if A[0]:
                    break
                pairs = sum(1 << free for free in available(A, p))
                if A in ap:
                    require(pairs == trace(p, m), ("trace", p, m, A))
                else:
                    require(pairs < trace(p, m), ("nonprogression", p, m, A))
                tested += 1
    print(f"Cyclic link graphs counted (including nonprogressions): {tested}.")


def check_minimum():
    # Compare classification by a distinguished smallest set to direct
    # enumeration by two arbitrary sets, retaining all ties.
    cases = 0
    for p in (5, 7):
        counts = [[[0]*(p+1) for _ in range(p+1)] for _ in range(p+1)]
        for a in range(p+1):
            for A in combinations(range(p), a):
                for B, free in enumerate(available(A, p)):
                    for c in range(free+1):
                        counts[a][B.bit_count()][c] += comb(free, c)
        for m in range(2, p//2+1):
            R = range(m, p+1)
            direct = sum(counts[i][j][k] for i in R for j in R for k in R
                         if min(i, j, k) == m)
            marked = (3*sum(counts[m][j][k] for j in R for k in R)
                      - 3*sum(counts[m][m][k] for k in R) + counts[m][m][m])
            require(direct == marked, ("ties", p, m))
            cases += 1
    print(f"Exact minimum-size counts checked by inclusion-exclusion: {cases}.")


if __name__ == "__main__":
    check_links()
    check_minimum()
