"""Exact, independent Pauli conjugation checks for every marked subset."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from feedforward import compile_axes

from collections import defaultdict
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise SystemExit("Enable assertions by running Python without -O.")


def commute(n, p, q):
    return (((p >> n) & q) ^ ((q >> n) & p)).bit_count() % 2 == 0


# Independent exact matrix test. A coefficient (a,b,u) is (a+ib)*exp(i*pi*u/4).
# All nonzero entries have u in {0,1}. No floating point operations occur.
def times_i(v, exponent):
    a, b, u = v
    return ((a, b, u), (-b, a, u), (-a, -b, u), (b, -a, u))[exponent % 4]


@lru_cache(None)
def rotation(n, chosen):
    """Matrix of product(I-iP) where a negative label negates its axis."""
    size = 1 << n
    rng = range(size)
    A = [[(int(r == c), 0, 0) for c in rng] for r in rng]
    for p in chosen:
        x, z = abs(p) & (size-1), abs(p) >> n
        # P = i^popcount(x&z) X^x Z^z in the Hermitian convention.
        fresh = [row[:] for row in A]
        for r in rng:
            phase = (x & z).bit_count() - 1 + 2*(p < 0) + 2*(r & z).bit_count()
            for c in rng:
                a, b, _ = times_i(A[r][c], phase)
                h, k, _ = A[r ^ x][c]
                fresh[r ^ x][c] = (a+h, b+k, 0)
        A = fresh
    return A


@lru_cache(None)
def direct(n, chosen, marked):
    """Test D product(I-iP) D^dagger for Cliffordness, D on marked sites."""
    size = 1 << n
    rng = range(size)
    A = [row[:] for row in rotation(n, chosen)]
    for r in rng:
        for c in rng:
            a, b, _ = A[r][c]
            if a or b:
                q, u = divmod((r & marked).bit_count() - (c & marked).bit_count(), 2)
                A[r][c] = times_i((a, b, u), q)

    # For every input generator G, solve A G = P' A by matching rows.
    # A Pauli P' acts by an XOR permutation and a linear sign times i^k.
    lookup = {tuple(times_i(v, k) for v in A[r]): (r, k)
              for r in rng for k in range(4)}
    assert len(lookup) == 4*size
    for j in range(n):
        bit = 1 << j
        for X in (True, False):
            phases = []
            for r in rng:
                row = (tuple(A[r][c ^ bit] for c in rng) if X else
                       tuple(times_i(A[r][c], 2*bool(c & bit)) for c in rng))
                if row not in lookup:
                    return False
                source, k = lookup[row]
                if r == 0:
                    shift = source
                if source != r ^ shift:
                    return False
                phases.append(k)
            z = sum(1 << h for h in range(n) if phases[1 << h] != phases[0])
            if any((k - phases[0] - 2*(r & z).bit_count()) % 4
                   for r, k in enumerate(phases)):
                return False
    return True


def frames(n, P=(), space=frozenset({0})):
    """Unordered independent commuting frames. Reordering only renames inputs."""
    start = P[-1]+1 if P else 1
    if len(P) == n:
        yield P
        return
    for p in range(start, 1 << (2*n)):
        if p not in space and all(commute(n, p, q) for q in P):
            yield from frames(n, P+(p,), space | {p ^ q for q in space})


def words(n, axes, signs):
    def letter(p, j):
        return "IXZY"[(p >> j & 1) + 2*(p >> (j+n) & 1)]
    return [("-" if signs >> i & 1 else "") +
            "".join(letter(p, j) for j in range(n)) for i, p in enumerate(axes)]


def check_late(n, axes, signs, plan, s):
    """Verify the implemented inverse using matrix entries, including their phases."""
    r = plan.representative(plan.message(s))
    assert plan.message(r) == plan.message(s)
    sites, turns = plan.late(s, r)
    diff = [(i, (s >> i & 1) - (r >> i & 1)) for i in range(n) if (s ^ r) >> i & 1]
    assert turns == diff and len(set(sites)) == len(sites)
    neg = sum(1 << j for j in sites)
    assert neg & ~plan.marked == 0
    chosen = tuple(axes[i]*t*(-1 if signs >> i & 1 else 1) for i, t in turns)
    # D A D^dagger = omega^(-number of negative axes) S_neg A.
    # The proposed inverse first cancels S_neg and then inverts A.
    for y, row in enumerate(rotation(n, chosen)):
        for x, (a, b, _) in enumerate(row):
            if a or b:
                actual = (y & plan.marked).bit_count() - (x & plan.marked).bit_count()
                assert actual == 2*(neg & y).bit_count()-len(sites)


def check(n):
    count = checks = late = 0
    seen = defaultdict(set)
    for P in frames(n):
        count += 1
        for marked in range(1 << n):
            plan = compile_axes(words(n, P, 0), marked)
            active = sum(bool(p & marked) for p in P)
            assert plan.active.bit_count() == active
            seen[active, marked.bit_count()].add(len(plan.rows))
            for d in range(1 << n):
                predicted = "1" not in plan.message(d)
                chosen = tuple(p for i, p in enumerate(P) if d >> i & 1)
                assert direct(n, chosen, marked) == predicted, (n, P, marked, d)
                checks += 1
            # Exhaust signs through two wires, then use the positive convention.
            for signs in range(1 << n if n <= 2 else 1):
                signed = compile_axes(words(n, P, signs), marked) if signs else plan
                assert signed.rows == plan.rows
                for s in range(1 << n):
                    check_late(n, P, signs, signed, s)
                    late += 1
    assert count == {1: 3, 2: 45, 3: 3780}[n]
    assert set(seen) == {(m, q) for m in range(n+1) for q in range(n+1) if q or not m}
    for (m, q), widths in seen.items():
        assert min(widths) == m - min(m//2, q//2) and max(widths) == m
    print(f"n={n}: {count} frames, {checks} difference tests, {late} recovery tests")
    return checks, late


if __name__ == "__main__":
    assert compile_axes(["XX", "YY"]).rows == (3,)
    assert compile_axes(["XX", "YY"], 1).rows == (1, 2)
    totals = tuple(map(sum, zip(*(check(n) for n in (1, 2, 3)))))
    print("All exact checks passed:", totals)
