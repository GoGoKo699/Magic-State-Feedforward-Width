"""Exact tests for the support-rank lemma and the sharp one-qubit gap."""
from itertools import combinations, permutations, product
from collections import Counter
from math import factorial

if not __debug__:
    raise SystemExit("Run without -O.")


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)


def spaces(n, k):
    """All k-spaces in n coordinates via reduced row echelon generators."""
    for pivots in combinations(range(n), k):
        free = [(i, j) for i, p in enumerate(pivots)
                for j in range(p+1, n) if j not in pivots]
        for choice in range(1 << len(free)):
            rows = [1 << p for p in pivots]
            for t, (i, j) in enumerate(free):
                rows[i] |= ((choice >> t) & 1) << j
            yield rows


def support_test(q):
    low = (1 << q)-1
    tested = permutations_found = 0
    for k in range(q, 2*q+1):
        for rows in spaces(2*q, k):
            if rank(x & low for x in rows) < q or rank(x >> q for x in rows) < q:
                continue
            tested += 1
            columns = [sum(((v >> j) & 1) << i for i, v in enumerate(rows))
                       for j in range(2*q)]
            paired = sorted(columns[:q]) == sorted(columns[q:])
            elements = [0]
            for v in rows:
                elements += [u ^ v for u in elements]
            counts = Counter()
            for h in elements:
                matrix = [sum(((h & v & w).bit_count() % 2) << i
                              for i, w in enumerate(rows)) for v in rows]
                counts[rank(matrix)] += 1
            size = len(elements)
            assert (counts[0] == size) == paired
            if paired:
                permutations_found += 1
            else:
                assert 4*counts[0] <= size and 2*counts[1] <= size
    assert permutations_found == factorial(q)
    print(f"q={q}: {tested} supports, {permutations_found} permutations")


# A real pair (a,b) denotes a + b*sqrt(2). For the Bloch rotation below,
# coefficients are scaled by two. Compare pairs without rounding.
def nonnegative(a, b):
    if a >= 0 and b >= 0:
        return True
    if a < 0 and b <= 0:
        return False
    return a*a >= 2*b*b if a >= 0 else 2*b*b >= a*a


def one_wire():
    # Rotation by pi/2 about (X+Y)/sqrt(2), the image of the X quarter-turn.
    one, root, minus, zero = (1, 0), (0, 1), (0, -1), (0, 0)
    twice_R = [[one, one, root], [one, one, minus], [minus, root, zero]]
    total = attaining = 0
    for p in permutations(range(3)):
        sign = (-1)**sum(a > b for a, b in combinations(p, 2))
        for x, y in product((-1, 1), repeat=2):
            # All proper signed permutations are precisely the one-wire Cliffords.
            signs = (x, y, sign*x*y)
            a, b = (sum(signs[i]*twice_R[i][p[i]][j] for i in range(3))
                    for j in range(2))
            # 8 F_e = 2 + 2 Tr(W^T R) = 2+a+b sqrt(2).
            assert nonnegative(1-a, 2-b)
            attaining += (a, b) == (1, 2)
            total += 1
    assert total == 24 and attaining > 0
    print(f"One wire: {total} Cliffords, best fidelity (3 + 2 sqrt(2))/8")


if __name__ == "__main__":
    for q in range(1, 4):
        support_test(q)
    one_wire()
