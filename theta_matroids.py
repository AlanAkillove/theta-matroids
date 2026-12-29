"""Exact flat counts for four paths. Python 3.10+, standard library."""
import argparse
from math import comb


def multiply(a, b, degree):
    out = [0] * (degree + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:degree + 1 - i]):
                out[i + j] += x * y
    return out


class ThetaMatroid:
    def __init__(self, *paths):
        if len(paths) != 4 or any(type(m) is not int or m < 1 for m in paths):
            raise ValueError("Use four positive integer path lengths")
        self.paths = paths
        self.rank = sum(paths) - 3

    def cyclic_counts(self, max_defect=None):
        """Return h_0 through h_min(max_defect, rank), inclusive."""
        if max_defect is not None and (type(max_defect) is not int or max_defect < 0):
            raise ValueError("Expected a nonnegative integer")
        d = self.rank if max_defect is None else min(max_defect, self.rank)
        p, f, q = [1], [1], [1]
        for m in self.paths:
            tail = [comb(m, j + 1) for j in range(1, min(m, d + 1))]
            p = multiply(p, [1] + tail, d)
            f = multiply(f, [0] + tail, d)
            q = multiply(q, [m] + tail, d)
        return [p[i] - f[i] + (q[i - 1] if i else 0) for i in range(d + 1)]

    def whitney_numbers(self):
        return self.cyclic_counts()[::-1]

    def log_concavity_difference(self, d):
        if type(d) is not int or not 0 < d < self.rank:
            raise ValueError("Expected an interior index")
        h = self.cyclic_counts(d + 1)
        return h[d] ** 2 - h[d - 1] * h[d + 1]

    def failures(self):
        """The four-path union theorem leaves only corank two to test.

        Multiplying through degree three suffices even for huge path lengths.
        In ranks one and two there is no interior corank two.
        """
        if self.rank <= 2:
            return []
        return [2] if self.log_concavity_difference(2) < 0 else []


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=int, nargs="*", help="four positive lengths")
    args = parser.parse_args()
    if args.paths and (len(args.paths) != 4 or min(args.paths) < 1):
        parser.error("supply exactly four positive integers")
    for paths in ([tuple(args.paths)] if args.paths else
                  [(25, 25, 25, 1), (26, 26, 26, 1), (25, 26, 26, 1)]):
        model = ThetaMatroid(*paths)
        print("Paths", paths, "rank", model.rank)
        if model.rank > 2:
            print("h1 h2 h3 =", *model.cyclic_counts(3)[1:])
            print("Gap at corank two =", model.log_concavity_difference(2))
        print("Failed interior coranks =", model.failures())
