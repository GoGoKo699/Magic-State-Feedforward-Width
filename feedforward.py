"""Compile the minimum fixed-length message and its two Clifford corrections.

Python 3.10+. Example: python3 feedforward.py XX YY --record 01
String order is wire 1, wire 2, ... . Bit i of an integer is wire i+1.
"""
import argparse
import json
from dataclasses import dataclass


def bits(x):
    while x:
        bit = x & -x
        yield bit.bit_length() - 1
        x ^= bit


def mask(text, size):
    if len(text) != size or set(text) - set("01"):
        raise ValueError(f"expected {size} binary digits in wire order")
    return sum((v == "1") << i for i, v in enumerate(text))


def pauli(word, n):
    """Return x,z,k for the signed Hermitian Pauli i^k X^x Z^z."""
    letters = word[1:] if word.startswith(("+", "-")) else word
    if len(letters) != n or set(letters) - set("IXYZ"):
        raise ValueError(f"expected a signed or unsigned {n}-letter Pauli")
    x = sum((v in "XY") << j for j, v in enumerate(letters))
    z = sum((v in "ZY") << j for j, v in enumerate(letters))
    return x, z, ((x & z).bit_count() + 2*word.startswith("-")) % 4


def anticommutes(x, z, u, v):
    return ((x & v) ^ (z & u)).bit_count() % 2


def elimination(columns):
    """Solve for coordinates in an independent binary column family."""
    basis = {}
    for i, label in enumerate(columns):
        a = 1 << i
        while label:
            j = label.bit_length() - 1
            if j not in basis:
                basis[j] = label, a
                break
            label ^= basis[j][0]
            a ^= basis[j][1]
        else:
            raise ValueError("dependent Pauli axes")

    def solve(label):
        a = 0
        while label:
            j = label.bit_length() - 1
            if j not in basis:
                return None
            label ^= basis[j][0]
            a ^= basis[j][1]
        return a
    return solve


@dataclass(frozen=True)
class Plan:
    axes: tuple
    marked: int
    active: int
    rows: tuple
    pivots: tuple

    def message(self, s):
        """Record mask to the bits due before execution."""
        if not 0 <= s < 1 << len(self.axes):
            raise ValueError("record out of range")
        return "".join(str((s & row).bit_count() % 2) for row in self.rows)

    def representative(self, message):
        """This step sees only the early message. Free roots are set to zero."""
        values = mask(message, len(self.rows))
        return sum(1 << self.pivots[j] for j in bits(values))

    def late(self, s, r):
        """Return (S-dagger sites, rotations) in chronological order.

        A rotation (i,t) means exp(+i*pi*t*P_i/4) about the signed axis.
        Indices here are zero-based. The CLI displays one-based sites.
        """
        if self.message(s) != self.message(r):
            raise ValueError("representative belongs to a different class")
        turns = [(i, 1 if s >> i & 1 else -1) for i in bits(s ^ r)]
        negative = []
        for j in bits(self.marked):
            # Track A Z_j A^dagger with A = C S^(s-r) C^dagger.
            x, z, k = 0, 1 << j, 0
            for i, t in turns:
                u, v, a = self.axes[i]
                if anticommutes(x, z, u, v):
                    # Conjugation multiplies on the left by -i*t*P_i.
                    k = (a + k - t + 2*(v & x).bit_count()) % 4
                    x, z = x ^ u, z ^ v
            if x or z.bit_count() != 1 or not z & self.marked or k % 2:
                raise ArithmeticError("invalid residual Clifford")
            if k == 2:
                negative.append(z.bit_length() - 1)
        return sorted(negative), turns


def compile_axes(words, marked=None):
    """Compile the ordered signed images C Z_i C^dagger and output T mask."""
    n = len(words)
    if not n:
        raise ValueError("supply at least one axis")
    axes = tuple(pauli(w, n) for w in words)
    if marked is None:
        marked = (1 << n)-1
    if not 0 <= marked < 1 << n:
        raise ValueError("marked mask out of range")
    for i, (x, z, _) in enumerate(axes):
        if any(anticommutes(x, z, u, v) for u, v, _ in axes[:i]):
            raise ValueError("noncommuting Pauli axes")
    solve = elimination(x | (z << n) for x, z, _ in axes)
    buckets = {}
    active = 0
    for j in bits(marked):
        group = sum(((x >> j) & 1) << i for i, (x, _, _) in enumerate(axes))
        active |= group
        buckets.setdefault(group, []).append(j)

    links = [set() for _ in axes]
    pinned = 0
    for group, sites in buckets.items():
        tie = 0
        if len(sites) == 2:
            d = solve(sum(1 << (n+j) for j in sites))
            if d is not None and d & ~group == 0:
                tie = d
        pinned |= group & ~tie
        if tie:
            h, *rest = bits(tie)
            for i in rest:
                links[h].add(i)
                links[i].add(h)

    rows, pivots = [], []
    unseen = set(bits(active))
    for i in range(n):
        if i not in unseen:
            continue
        group, todo = set(), [i]
        while todo:
            j = todo.pop()
            if j in unseen:
                unseen.remove(j)
                group.add(j)
                todo.extend(links[j])
        fixed = any(pinned >> j & 1 for j in group)
        root = max(group)
        for j in sorted(group):
            if fixed or j != root:
                rows.append((1 << j) if fixed else (1 << j) | (1 << root))
                pivots.append(j)
    return Plan(axes, marked, active, tuple(rows), tuple(pivots))


def missing_parities(plan, known):
    """Independent extra record parities needed beyond the available ones."""
    basis = {}

    def extend(v):
        if not 0 <= v < 1 << len(plan.axes):
            raise ValueError("parity mask out of range")
        while v:
            j = v.bit_length() - 1
            if j not in basis:
                basis[j] = v
                return True
            v ^= basis[j]
        return False

    for row in known:
        extend(row)
    return tuple(row for row in plan.rows if extend(row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("axes", nargs="+", help="signed Pauli words, one per input")
    parser.add_argument("--marked", help="T layer mask, e.g. 101 (default all)")
    parser.add_argument("--record", help="simulate one complete record, e.g. 010")
    parser.add_argument("--known", action="append",
                        help="available parity mask, repeat for each known parity")
    args = parser.parse_args()
    n = len(args.axes)
    try:
        plan = compile_axes(args.axes, None if args.marked is None else mask(args.marked, n))
        out = dict(width=len(plan.rows), active_inputs=plan.active.bit_count(),
                   xor_inputs=[[i+1 for i in bits(row)] for row in plan.rows])
        if args.known:
            extra = missing_parities(plan, [mask(k, n) for k in args.known])
            out["additional_xor_inputs"] = [[i+1 for i in bits(row)] for row in extra]
        if args.record is not None:
            s = mask(args.record, n)
            msg = plan.message(s)
            r = plan.representative(msg)
            sites, turns = plan.late(s, r)
            out.update(message=msg, early_S_dagger=[i+1 for i in bits(r)],
                       late_S_dagger=[j+1 for j in sites],
                       late_exp_positive_i_pi_over_4=[
                           dict(axis=args.axes[i], multiplier=t) for i, t in turns])
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
