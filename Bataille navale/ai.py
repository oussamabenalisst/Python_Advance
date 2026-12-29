import random
from board import SIZE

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

    return

def update_targets(result, position, attacked, targets):
    return