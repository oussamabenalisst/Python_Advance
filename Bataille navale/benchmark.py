import random
from board import MISS,HIT,SIZE , FLEET_SIZES,validate_position,create_board_score
import numpy as np


def placement_score_target(fleet , board):
    fleet_prp={
        "Porte-avions": [[]],
        "Croiseur": [[]],
        "Contre-torpilleur": [[]],
        "Sous-marin": [[]],
        "Torpilleur": [[]]
    }
    board_score=create_board_score()
    for ship, size in FLEET_SIZES.items():
        if fleet[ship]:
            for i in range(SIZE):
                j=0
                while j < SIZE:
                    if board[i,j] not in [MISS,HIT]:
                        if validate_position(board, (i, j), "H", size):
                            fleet_prp[ship].append([(i, j) for j in range(size)])
                            for k in range(size):
                                board_score[i][j+k]+=1
                            j+=size
                    else:
                        j+=1
            for j in range(SIZE):
                i=0
                while i < SIZE:
                    if board[i,j] not in [MISS,HIT]:
                        if validate_position(board, (i, j), "V", size):
                            fleet_prp[ship].append([(i, j) for i in range(size)])
                            for k in range(size):
                                board_score[i+k][j]+=1
                            i+=size
                    else:
                        i+=1
    return  board_score



def best_score(board_score):
    max_score = np.max(board_score)
    if max_score == 0:
        return None
    best_positions = np.argwhere(board_score == max_score)
    return random.choice(best_positions)