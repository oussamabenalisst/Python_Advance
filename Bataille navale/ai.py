import random
from board import MISS,HIT,SIZE , FLEET_SIZES,validate_position,create_board_score
import numpy as np


def random_target(attacked):
    candidates = [
        (r, c)
        for r in range(SIZE)
        for c in range(SIZE)
        if (r, c) not in attacked
    ]
    if not candidates:
        return None
    return random.choice(candidates)

def choose_target(attacked, targets):
    candidates = [pos for pos in targets if pos not in attacked]
    if not candidates:
        return None
    return random.choice(candidates)

def update_targets(result, position, attacked, targets):
    if result == "hit !" and position is not None:
        r, c = position
        neighbors = [
            (r - 1, c), (r + 1, c),
            (r, c - 1), (r, c + 1)
        ]
        for neighbor in neighbors:
            nr, nc = neighbor
            if 0 <= nr < SIZE and 0 <= nc < SIZE and neighbor not in attacked and neighbor not in targets:
                targets.append(neighbor)
    return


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
    return np.unravel_index(np.argmax(board_score), board_score.shape)