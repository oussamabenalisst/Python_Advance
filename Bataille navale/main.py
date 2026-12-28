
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
    display_boards,
    parse_position,
    compute_random_position
)
from ai import choose_target, update_targets

SHIP_SIZES = {
    "Porte-avions": 5,
    "Croiseur": 4,
    "Contre-torpilleur": 3,
    "Sous-marin": 3,
    "Torpilleur": 2,
}

def control_player_input(computer_board, computer_fleet):
    position_str = input("Entrez la position à attaquer (ex: A5) : ").strip().upper()
    player_attacked = parse_position(position_str)
    result = attack(computer_board, computer_fleet, player_attacked)
    while player_attacked is None or result in ["already attacked !",None]:
        position_str = input("Position invalide. Entrez la position à attaquer (ex: A5) : ").strip().upper()
        player_attacked = parse_position(position_str)
        result = attack(computer_board, computer_fleet, player_attacked)
    return result

def control_computer_input(player_board, player_fleet):
    computer_attacked = compute_random_position()
    attack_result = attack(player_board, player_fleet, computer_attacked)
    while attack_result == "already attacked !":
        computer_attacked = compute_random_position()
        attack_result = attack(player_board, player_fleet, computer_attacked)
    return attack_result

def play_vs_computer(strategy="random"):
    player_board = create_board()
    computer_board = create_board()
    player_fleet = place_fleet(player_board)
    computer_fleet = place_fleet(computer_board)
    display_boards(player_board, computer_board, hide_computer_ships=True)
    while True:
        print(control_player_input(computer_board, computer_fleet))
        display_boards(player_board, computer_board, hide_computer_ships=True)
        if strategy == "hunt_target":
            computer_targets = []
            if computer_targets ==[]:
                computer_attacked = compute_random_position()
                attack_result = attack(player_board, player_fleet, computer_attacked)
                while attack_result == "already attacked !":
                    computer_attacked = compute_random_position()
                    attack_result = attack(player_board, player_fleet, computer_attacked)
                if attack_result == "hit!":
                    computer_targets = neighbors(computer_attacked)
            else:
                computer_attacked = choose_target(computer_targets)
                attack_result = attack(player_board, player_fleet, computer_attacked)
                if attack_result == "hit!":
                    update_targets(computer_targets, computer_attacked)
                else:
                    computer_targets.remove(computer_attacked)
        else:
            print(control_computer_input(player_board, player_fleet))
            display_boards(player_board, computer_board, hide_computer_ships=True)
        if all(not positions for positions in computer_fleet.values()):
            print("Félicitations ! Vous avez gagné !")
            return
        if all(not positions for positions in player_fleet.values()):
            print("L'ordinateur a gagné !")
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