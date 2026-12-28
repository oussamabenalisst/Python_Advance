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
            if validate_position(board, position, direction, size):
                for i in range(size):
                    if direction == "H":
                        fleet[ship].append((position[0], position[1] + i))
                    else:
                        fleet[ship].append((position[0] + i, position[1]))
                    board[fleet[ship][-1][0]][fleet[ship][-1][1]] = SHIP
                break
    return fleet

def parse_position(position_str):
    if len(position_str) < 2 or len(position_str) > 3:
        return None
    letter = position_str[0].upper()
    if letter not in LETTERS:
        return None
    try:
        number = int(position_str[1:]) - 1
    except ValueError:
        return None
    if number < 0 or number >= SIZE:
        return None
    return (number, LETTERS.index(letter))

def attack(board, fleet, position):
    if position is None:
        return "Position invalide !"
    row, col = position
    if board[row][col] in [HIT, MISS]:
        return "already attacked !"
    if board[row][col] == SHIP:
        board[row][col] = HIT
        for ship, positions in fleet.items():
            if position in positions:
                positions.remove(position)
                if not positions:
                    return(f"sunk {ship} !")
                return "hit !"
    elif board[row][col] == WATER:
        board[row][col] = MISS
    return "miss !"

def compute_random_position():
    return random.randint(0, SIZE - 1), random.randint(0, SIZE - 1)

def neighbors(position) :
    row, col = position
    neighbor_positions = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if abs(dr) + abs(dc) == 1:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < SIZE and 0 <= new_col < SIZE:
                    neighbor_positions.append((new_row, new_col))
    return neighbor_positions

def display_boards(player_board, enemy_board , hide_computer_ships=False):
    print("Votre plateau :")
    print("  " + " ".join(LETTERS))
    for i in range(SIZE):
        print(f"{i + 1:2} " + " ".join(player_board[i]))
    if hide_computer_ships:
        print("\nPlateau de l'ennemi :")
        print("  " + " ".join(LETTERS))
        for i in range(SIZE):
            row_display = []
            for cell in enemy_board[i]:
                if cell == SHIP:
                    row_display.append(WATER)
                else:
                    row_display.append(cell)
            print(f"{i + 1:2} " + " ".join(row_display))
    else:
        print("\nPlateau de l'ennemi :")
        print("  " + " ".join(LETTERS))
        for i in range(SIZE):
            print(f"{i + 1:2} " + " ".join(enemy_board[i]))
    return