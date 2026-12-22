import unittest
from grid_utils import get_neighbors

class TestUtils(unittest.TestCase):
    def test_corner_neighbors(self):
        neighbors = set(get_neighbors(0, 0, 3, 3))
        expected = {(0, 1), (1, 0), (1, 1)}
        self.assertEqual(neighbors, expected)

    def test_edge_neighbors(self):
        neighbors = set(get_neighbors(0, 1, 3, 3))
        expected = {(0, 0), (0, 2),
                    (1, 0), (1, 1), (1, 2)}
        self.assertEqual(neighbors, expected)

    def test_center_neighbors(self):
        neighbors = set(get_neighbors(1, 1, 3, 3))
        expected = {(0, 0), (0, 1), (0, 2),
                    (1, 0), (1, 2),
                    (2, 0), (2, 1), (2, 2)}
        self.assertEqual(neighbors, expected)