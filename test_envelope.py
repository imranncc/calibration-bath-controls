import unittest
from envelope import grid


class Grid(unittest.TestCase):
    def test_coverage(self):
        rows = list(grid())
        self.assertEqual(len({r[:4] for r in rows}), 36)
        for name in ('PI', 'placed'):
            subset = [r for r in rows if r[0]==name]
            self.assertEqual({r[1] for r in subset}, {2,4,7})
            self.assertTrue(any(r[-1] is None for r in subset))
            self.assertEqual(sum(r[-1] is None for r in subset), 4 if name=="PI" else 5)
            worst = max(subset, key=lambda r:r[4])
            self.assertEqual(worst[1:4], (2,12,1))
            self.assertTrue(all(r[-1] for r in subset if r[2:4]==(0,0)))
