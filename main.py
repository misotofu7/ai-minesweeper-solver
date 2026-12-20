from minesweeper import Minesweeper

# testing program
game = Minesweeper(5, 5, 3)
game.place_mines()
game.count_neighbors()
game.print_board()