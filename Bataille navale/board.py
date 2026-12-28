import random
SIZE = 10
ROWS = 10
COLS = 10
LETTERS = "ABCDEFGHIJ"


WATER = "~"
SHIP = "B"
HIT = "X"
MISS = "O"


FLEET_SIZES = {
    "Porte-avions": 5,
    "Croiseur": 4,
    "Contre-torpilleur": 3,
    "Sous-marin": 3,
    "Torpilleur": 2,
}


def create_board():
    return [[WATER] * SIZE for _ in range(SIZE)]

def validate_position(board, position, direction, size):
    row, col = position
    if direction == "H":
        if col + size > SIZE:
            return False
        for i in range(size):
            if board[row][col + i] != WATER:
                return False
    else:
        if row + size > SIZE:
            return False
        for i in range(size):
            if board[row + i][col] != WATER:
                return False
    return True

def place_fleet(board):
    fleet={
        "Porte-avions": [],
        "Croiseur": [],
        "Contre-torpilleur": [],
        "Sous-marin": [],
        "Torpilleur": []
    }
    for ship, size in FLEET_SIZES.items():
        while True:
            position = random.randint(0, SIZE - 1), random.randint(0, SIZE - 1)
            direction = random.choice(["H", "V"])
            if ship == "Porte-avions":
                for i in range(size):
                    if direction == "H":
                        fleet[ship].append((position[0], position[1] + i))
                    else:
                        fleet[ship].append((position[0] + i, position[1]))
                    board[fleet[ship][-1][0]][fleet[ship][-1][1]] = SHIP
                break
            else:
                if validate_position(board, position, direction, size):
                    for i in range(size):
                        if direction == "H":
                            fleet[ship].append((position[0], position[1] + i))
                        else:
                            fleet[ship].append((position[0] + i, position[1]))
                        board[fleet[ship][-1][0]][fleet[ship][-1][1]] = SHIP
                    break
                else:
                    continue
    return fleet


def attack(board, fleet, position):
    return

def neighbors(position) : 
    return

def display_boards(player_board, enemy_board):
    return