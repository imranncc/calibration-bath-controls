import unittest
from math import log
from probe import sense


class Probe(unittest.TestCase):
    def test_memory_and_reset(self):
        for _ in range(2):
            self.assertEqual(list(sense([1, 1, 0], log(2), 1)), [.5, .75, .375])
