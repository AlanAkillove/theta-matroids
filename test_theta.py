"""Independent check by enumerating graph flats as closed edge sets."""
import unittest
from itertools import combinations_with_replacement
from theta_matroids import ThetaMatroid


def flats(paths):
    edges = []
    v = 2
    for m in paths:
        chain = [0, *range(v, v + m - 1), 1]
        v += m - 1
        edges.extend(zip(chain, chain[1:]))
    result = [0] * v
    for mask in range(1 << len(edges)):
        labels = list(range(v))
        for i, (a, b) in enumerate(edges):
            if mask >> i & 1:
                x, y = labels[a], labels[b]
                labels = [x if z == y else z for z in labels]
        if all(labels[a] != labels[b] or mask >> i & 1
               for i, (a, b) in enumerate(edges)):
            result[v - len(set(labels))] += 1
    return result


class Checks(unittest.TestCase):
    def test_flats(self):
        for p in combinations_with_replacement(range(1, 4), 4):
            self.assertEqual(ThetaMatroid(*p).whitney_numbers(), flats(p), p)

    def test_examples(self):
        for p, gap in [((25,25,25,1), 6568923750), ((26,26,26,1), -14546142650),
                       ((25,26,26,1), -5518248125)]:
            t = ThetaMatroid(*p)
            self.assertEqual(t.log_concavity_difference(2), gap)
            self.assertEqual(t.failures(), [2] if gap < 0 else [])
        self.assertEqual(ThetaMatroid(1,25,26,26).cyclic_counts(3),
                         [1,17850,933425,49120475])

    def test_domain(self):
        for p in [(0,1,1,1), (1,1,1), (1,2,3,1.5)]:
            with self.assertRaises(ValueError):
                ThetaMatroid(*p)
        with self.assertRaises(ValueError):
            ThetaMatroid(1,1,1,1).log_concavity_difference(2)

    def test_grid(self):
        for p in combinations_with_replacement(range(1, 9), 4):
            model = ThetaMatroid(*p)
            h = model.cyclic_counts()
            all_gaps = [i for i in range(1, model.rank)
                        if h[i]**2 < h[i-1]*h[i+1]]
            self.assertEqual(model.failures(), all_gaps, p)

    def test_small_rank(self):
        self.assertEqual(ThetaMatroid(1, 1, 1, 1).failures(), [])
        self.assertEqual(ThetaMatroid(1, 1, 1, 2).failures(), [])

    def test_truncation(self):
        # Reject a full-sequence request before allocating storage.
        class Truncated(ThetaMatroid):
            def cyclic_counts(self, max_defect=None):
                if max_defect is None or max_defect > 3:
                    raise AssertionError("Only the first three counts are needed")
                return super().cyclic_counts(max_defect)
        n = 10**30
        self.assertEqual(Truncated(n, n, n, 1).failures(), [2])
