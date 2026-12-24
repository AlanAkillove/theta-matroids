"""Exact flat counts for four paths. Python 3.10+, standard library."""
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
        h = self.cyclic_counts()
        return [i for i in range(1, self.rank) if h[i] ** 2 < h[i-1] * h[i+1]]


if __name__ == "__main__":
    for paths in [(25,25,25,1), (26,26,26,1), (25,26,26,1)]:
        model = ThetaMatroid(*paths)
        print(paths, model.cyclic_counts(3), model.log_concavity_difference(2), model.failures())
