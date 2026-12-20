import random

class Minesweeper:
    def __init__(self, rows, cols, num_mines):
        self.rows = rows
        self.cols = cols
        self.num_mines = num_mines
        self.board = [[0 for _ in range(cols)] for _ in range(rows)]
        self.visible_board = [[-1 for _ in range(cols)] for _ in range(rows)]

    def place_mines(self):
        num_tiles = self.rows * self.cols

        # select unique mine tiles
        mines_i = random.sample(range(num_tiles), self.num_mines)
        
        for mine_i in mines_i:
            # convert the selected tile to row and column indices (flattening technique)
            row = mine_i // self.cols
            col = mine_i % self.cols

            # place the mine on the board (-2 represents a mine)
            self.board[row][col] = -2

    def count_neighbors(self):
        for row in range(self.rows):
            for col in range(self.cols):
                # skip mines
                if self.board[row][col] == -2:
                    continue

                # check all 8 neighbors (or bounds) and count mines
                mine_neighbors = 0
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        # skip center explicitly
                        if dr == 0 and dc == 0:
                            continue

                        neighbor_row = row + dr
                        neighbor_col = col + dc
                        if (0 <= neighbor_row < self.rows
                            and 0 <= neighbor_col < self.cols
                            and self.board[neighbor_row][neighbor_col] == -2
                        ):
                            mine_neighbors += 1

                # insert the number of mines in the current tile
                self.board[row][col] = mine_neighbors

    def print_board(self):
        for row in range(self.rows):
            print(self.board[row])