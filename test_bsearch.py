import random
import unittest

from bsearch import count, lower_bound, rotated_min_index, search_rotated, upper_bound


class TestBounds(unittest.TestCase):
    def test_against_a_scan(self):
        rng = random.Random(7)
        for _ in range(2000):
            a = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 15)))
            for x in range(-1, 11):
                self.assertEqual(lower_bound(a, x), next((i for i, v in enumerate(a) if v >= x), len(a)))
                self.assertEqual(upper_bound(a, x), next((i for i, v in enumerate(a) if v > x), len(a)))
                self.assertEqual(count(a, x), a.count(x))

    def test_small_cases(self):
        self.assertEqual(lower_bound([], 3), 0)
        self.assertEqual(lower_bound([1, 2, 2, 2, 5], 2), 1)
        self.assertEqual(upper_bound([1, 2, 2, 2, 5], 2), 4)


class TestRotated(unittest.TestCase):
    def test_every_rotation(self):
        rng = random.Random(11)
        for _ in range(3000):
            b = sorted(rng.sample(range(50), rng.randint(1, 12)))
            k = rng.randrange(len(b))
            a = b[k:] + b[:k]
            self.assertEqual(a[rotated_min_index(a)], min(a))
            for t in range(-1, 51):
                self.assertEqual(search_rotated(a, t), a.index(t) if t in a else -1)

    def test_two_values(self):
        # the case that breaks a strict < in the sorted-half test
        self.assertEqual(search_rotated([3, 1], 1), 1)
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1)
        self.assertEqual(rotated_min_index([4, 5, 6, 7, 0, 1, 2]), 4)


if __name__ == "__main__":
    unittest.main()
