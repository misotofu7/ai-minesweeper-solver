import unittest
from minesweeper import Minesweeper, MINE, HIDDEN
from grid_utils import get_neighbors

class TestMinesweeper(unittest.TestCase):
    # runs automatically before every individual test
    # use predetermined board so tests are reproducible
    def setUp(self):
        # 3x3 game with only 1 mine
        self.game = Minesweeper(3, 3, 1)

        self.game.board = [
            [MINE, 1, 0],
            [1,    1, 0],
            [0,    0, 0]
        ]

    def test_initial_state(self):
        self.assertEqual(self.game.revealed_safe_count, 0)
        self.assertFalse(self.game.game_over)
        self.assertFalse(self.game.won)

    def test_reveal_mine(self):
        self.game.reveal(0, 0)
        self.assertTrue(self.game.game_over)
        self.assertFalse(self.game.won)
        self.assertEqual(self.game.revealed_safe_count, 0)

    def test_reveal_number(self):
        self.game.reveal(0, 1)
        self.assertEqual(self.game.revealed_safe_count, 1)
        self.assertEqual(self.game.visible_board[0][1], 1)

    def test_reveal_twice(self):
        self.game.reveal(0, 1)
        self.game.reveal(0, 1)
        self.assertEqual(self.game.revealed_safe_count, 1)

    def test_flood_fill(self):
        self.game.reveal(2, 2)
        for row in range(self.game.rows):
            for col in range(self.game.cols):
                if self.game.board[row][col] != MINE:
                    self.assertEqual(self.game.visible_board[row][col], self.game.board[row][col])
        self.assertEqual(self.game.revealed_safe_count, 8)
        self.assertTrue(self.game.game_over)
        self.assertEqual(self.game.visible_board[0][0], HIDDEN)
        self.assertTrue(self.game.won)

    # edge cases
    def test_reveal_out_of_bounds(self):
        self.game.reveal(-1, -1)
        self.assertEqual(self.game.revealed_safe_count, 0)

    def test_reveal_after_loss(self):
        self.game.reveal(0, 0)
        self.game.reveal(0, 1)
        self.assertTrue(self.game.game_over)
        self.assertFalse(self.game.won)
        self.assertEqual(self.game.revealed_safe_count, 0)
        self.assertEqual(self.game.visible_board[0][1], HIDDEN)

    def test_reveal_after_win(self):
        self.game.reveal(2, 2)
        self.game.reveal(0, 0)
        self.assertEqual(self.game.revealed_safe_count, 8)
        self.assertEqual(self.game.visible_board[0][0], HIDDEN)
        self.assertTrue(self.game.game_over)
        self.assertTrue(self.game.won)

    def test_reset(self):
        # win the game before reset
        self.game.reveal(2, 2)
        self.assertTrue(self.game.won)

        self.game.reset()
        self.assertFalse(self.game.won)
        self.assertFalse(self.game.game_over)
        self.assertEqual(self.game.revealed_safe_count, 0)
        self.assertEqual(self.game.num_mines, 1)

        # make sure all tiles are hidden again
        self.assertTrue(all(
            cell == HIDDEN
            for row in self.game.visible_board
            for cell in row
        ))

        # make sure board has the exact number of mines after reset
        mine_count = sum(
            cell == MINE
            for row in self.game.board
            for cell in row
        )

        self.assertEqual(mine_count, self.game.num_mines)