from minesweeper import Minesweeper
import benchmark

# testing
game = Minesweeper(5, 5, 3)
# game.place_mines()
# game.count_neighbors()
# game.print_board()

game.board = [
    [0, 0, 1, -2, 1],
    [0, 0, 1,  1, 1],
    [1, 1, 0,  0, 0],
    [-2, 1, 0, 0, 0],
    [1, 1, 0,  0, 0]
]

game.reveal(0,0)
game.print_visible_board()