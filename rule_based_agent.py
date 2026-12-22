import random
from collections import deque
from minesweeper import HIDDEN

class RuleBasedAgent:
    def deduce(self, visible_board):
        known_mines = set()
        safe_tiles = set()
        queue = deque()
        in_queue = set()

        