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
