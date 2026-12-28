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


def place_fleet(board):
    return

def attack(board, fleet, position):
    return

def neighbors(position) : 
    return

def display_boards(player_board, enemy_board):
    return