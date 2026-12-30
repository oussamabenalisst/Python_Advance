import random
from board import HIT,MISS,SIZE,FLEET_SIZES,create_board_score
import numpy as np


def placement_score_target(fleet, board):
    board_score = create_board_score()
    for ship, size in FLEET_SIZES.items():
        if fleet[ship]:
            for i in range(SIZE):
                j = 0
                while j < SIZE:
                    if j + size <= SIZE and all(
                        board[i][j + k] not in [MISS, HIT] for k in range(size)):
                        for k in range(size):
                            board_score[i][j + k] += 1
                        j += 1
                    else:
                        j += 1
            for j in range(SIZE):
                i = 0
                while i < SIZE:
                    if i + size <= SIZE and all(
                        board[i + k][j] not in [MISS, HIT] for k in range(size)):
                        for k in range(size):
                            board_score[i + k][j] += 1
                        i += 1
                    else:
                        i += 1
    return board_score



def best_score(board_score):
    max_score = np.max(board_score)
    if max_score == 0:
        return None
    best_positions = np.argwhere(board_score == max_score)
    idx = random.randrange(len(best_positions))
    r, c = best_positions[idx]
    return (int(r), int(c))