import random
from minesweeper import HIDDEN

class RandomAgent:
    def choose_action(self, visible_board):
        available_actions = []

        for r, row in enumerate(visible_board):
            for c, cell in enumerate(row):
                if cell == HIDDEN:
                    available_actions.append((r, c))

        # randomly select one available action and return it
        return random.choice(available_actions)