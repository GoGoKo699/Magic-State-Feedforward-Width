"""Enumeration-based tests of the extra message length and user inputs."""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from feedforward import compile_axes, missing_parities

if not __debug__:
    raise SystemExit("Run without -O.")


def values(rows, s):
    return tuple((row & s).bit_count() % 2 for row in rows)


def check_case(plan, known):
    extra = missing_parities(plan, known)
    classes, chosen = {}, {}
    for s in range(1 << len(plan.axes)):
        y = values(known, s)
        msg = plan.message(s)
        classes.setdefault(y, set()).add(msg)
        key = y, values(extra, s)
        assert chosen.setdefault(key, msg) == msg
    assert all(len(options) == 1 << len(extra) for options in classes.values())


def main():
    count = 0
    for words in (["XX", "YY"], ["XI", "IX"], ["XXI", "YYI", "XXX"],
                  ["XII", "IXI", "IIX"], ["ZZI", "IZZ", "XXX"]):
        n = len(words)
        for marked in range(1 << n):
            plan = compile_axes(words, marked)
            for k in range(n+1):
                for known in combinations(range(1, 1 << n), k):
                    check_case(plan, known)
                    count += 1
    pair = compile_axes(["XX", "YY"])
    assert pair.rows == (3,) and pair.representative("1") == 1
    assert missing_parities(pair, [3]) == ()
    assert missing_parities(compile_axes(["XX", "YY"], 1), [3]) == (1,)
    for u, v, h in product((0, 1), repeat=3):
        s = (u ^ h) | ((v ^ h) << 1)
        assert pair.message(s) == str(u ^ v)
    for bad in ([], ["I"], ["XX", "XX"], ["XI", "ZI"], ["X", "Y"], ["Q"]):
        try:
            compile_axes(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print(count, "observation cases, shared flip and invalid inputs passed")


if __name__ == "__main__":
    main()
