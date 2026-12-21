import random
from collections import deque

# define constants
MINE = -2
HIDDEN = -1

class Minesweeper:
    def __init__(self, rows, cols, num_mines):
        self.rows = rows
        self.cols = cols
        self.num_mines = num_mines
        self.total_safe_tiles = rows * cols - num_mines
        self.reset()

    def place_mines(self):
        num_tiles = self.rows * self.cols

        # select unique mine tiles
        mines_i = random.sample(range(num_tiles), self.num_mines)
        
        for mine_i in mines_i:
            # convert the selected tile to row and column indices (flattening technique)
            row = mine_i // self.cols
            col = mine_i % self.cols

            # place the mine on the board (-2 represents a mine)
            self.board[row][col] = MINE

    def get_neighbors(self, row, col):
        for dr in range(-1, 2):
            for dc in range(-1, 2):
                neighbor_row = row + dr
                neighbor_col = col + dc

                if ((dr == 0 and dc == 0)
                    or not (0 <= neighbor_row < self.rows and 0 <= neighbor_col < self.cols)
                ):
                    continue

                yield neighbor_row, neighbor_col

    def count_neighbors(self):
        for row in range(self.rows):
            for col in range(self.cols):
                # skip mines
                if self.board[row][col] == MINE:
                    continue

                # check all 8 neighbors (or bounds) and count mines
                mine_neighbors = 0
                for nr, nc in self.get_neighbors(row, col):
                    if self.board[nr][nc] == MINE:
                        mine_neighbors += 1

                # insert the number of mines in the current tile
                self.board[row][col] = mine_neighbors

    def print_board(self):
        for row in self.board:
            print(row)

    def print_visible_board(self):
        for row in self.visible_board:
            print(row)

    def reveal(self, row, col):
        if (not (0 <= row < self.rows and 0 <= col < self.cols)
            or self.game_over
            or self.visible_board[row][col] != HIDDEN
        ):
            return

        self.visible_board[row][col] = self.board[row][col]

        if self.board[row][col] == MINE:
            self.game_over = True
            return

        self.revealed_safe_count += 1

        if self.board[row][col] == 0:
            self.flood_fill(row, col)

        self.check_win()

    # when AI chooses tile, flood fill the tiles around it
    # perform BFS when selected tile is a 0
    def flood_fill(self, row, col):
        # initialize queue with starting coordinates
        queue = deque()
        queue.append((row, col))

        while queue:
            # remove first coordinate
            row, col = queue.popleft()

            # iterate through each of the 8 neighbors
            for nr, nc in self.get_neighbors(row, col):
                if (self.visible_board[nr][nc] != HIDDEN
                    or self.board[nr][nc] == MINE
                ):
                    continue

                # reveal neighbor in visible board
                self.visible_board[nr][nc] = self.board[nr][nc]
                self.revealed_safe_count += 1

                # if the neighbor is 0, add it to the queue
                if self.board[nr][nc] == 0:
                    queue.append((nr, nc))

    def check_win(self):
        if self.revealed_safe_count == self.total_safe_tiles:
            self.won = True
            self.game_over = True

    @property
    def completion_rate(self):
        return self.revealed_safe_count / self.total_safe_tiles

    # reset to make next episode in reinforcement learning have fresh environment
    def reset(self):
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.visible_board = [[HIDDEN for _ in range(self.cols)] for _ in range(self.rows)]
        self.game_over = False
        self.won = False
        self.revealed_safe_count = 0

        # randomly place mines
        self.place_mines()

        # calculate neighboring mine counts
        self.count_neighbors()