from minesweeper import Minesweeper
from random_agent import RandomAgent
import time
import random

# an episode is one gameplay round
def play_episode(game, agent):
    # reset environment
    game.reset()

    # initialize counter to count all moves made in the game by AI
    moves = 0

    # while the game isn't over
    while not game.game_over:
        # ask agent to choose a random action
        action = agent.choose_action(game.visible_board)

        # reveal the selected tile and its surroundings (argument unpacking)
        game.reveal(*action)

        # increment move counter
        moves += 1

    # return the game's outcome, move count, and revealed safe tile count
    return game.won, moves, game.revealed_safe_count

# run multiple episodes (default parameters)
def benchmark(agent, num_episodes, rows=5, cols=5, num_mines=3, seed=None):
    # if seed is provided, initialize random generator before creating game
    if seed is not None:
        random.seed(seed)

    # create a single Minesweeper instance
    game = Minesweeper(rows, cols, num_mines)

    # initialize variables for total wins, moves, and revealed safe tiles
    total_wins = 0
    total_moves = 0
    total_revealed_safe_tiles = 0

    # start timer
    start = time.perf_counter()

    # run play_episode() repeatedly
    for _ in range(num_episodes):
        outcome, moves, revealed_safe_tiles = play_episode(game, agent)
        if outcome:
            total_wins += 1
        total_moves += moves
        total_revealed_safe_tiles += revealed_safe_tiles

    # accumulate the results
    elapsed_time = time.perf_counter() - start

    # calculate and print the performance metrics
    win_rate = total_wins / num_episodes
    avg_moves = total_moves / num_episodes
    avg_board_completion = total_revealed_safe_tiles / (num_episodes * game.total_safe_tiles)

    print(f"Win rate: {win_rate:.2%}")
    print(f"Average moves: {avg_moves:.2f}")
    print(f"Average board completion: {avg_board_completion:.2%}")
    print(f"Execution time: {elapsed_time:.4f} seconds")

# if this file is being executed as the main program, then
# create random agent and run benchmark
if __name__ == "__main__":
    agent = RandomAgent()

    benchmark(agent, 10000, seed=42)
    benchmark(agent, 10000, seed=42)
    benchmark(agent, 10000, seed=123)