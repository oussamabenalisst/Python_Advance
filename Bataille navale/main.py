from board import (
    SIZE,
    WATER,
    SHIP,
    HIT,
    MISS,
    LETTERS,
    create_board,
    place_fleet,
    attack,
    neighbors,
    display_boards
)
from ai import choose_target, update_targets

SHIP_SIZES = {
    "Porte-avions": 5,
    "Croiseur": 4,
    "Contre-torpilleur": 3,
    "Sous-marin": 3,
    "Torpilleur": 2,
}


def play_vs_computer(strategy="random"):
    player_board = create_board()
    computer_board = create_board()
    player_fleet = place_fleet(player_board)
    computer_fleet = place_fleet(computer_board)
    display_boards(player_board, computer_board,player_fleet,computer_fleet, hide_computer_ships=True)
    player_attacked = set()
    computer_attacked = set()
    computer_targets = []

    return


def main():
    while True:
        print("\n===== BATAILLE NAVALE =====")
        print("1. Jouer contre l'ordinateur (Hunt and Target)")
        print("2. Jouer contre l'ordinateur (Aléatoire)")
        print("3. Quitter")
        choice = input("Votre choix : ").strip()
        if choice == "1":
            play_vs_computer(strategy="hunt_target")
        elif choice == "2":
            play_vs_computer(strategy="random")
        elif choice == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()