import os
import time

from board import (
    create_board,
    place_fleet,
    attack,
    neighbors,
    display_boards,
    parse_position,
)
from ai import choose_target, update_targets ,random_target

from benchmark import placement_score_target , best_score

def Titel():
        print('''\033[38;5;38m
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║   ██████╗  █████╗ ████████╗ █████╗ ██╗██╗     ██╗     ███████╗ ║
║   ██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗██║██║     ██║     ██╔════╝ ║
║   ██████╔╝███████║   ██║   ███████║██║██║     ██║     █████╗   ║
║   ██╔══██╗██╔══██║   ██║   ██╔══██║██║██║     ██║     ██╔══╝   ║
║   ██████╔╝██║  ██║   ██║   ██║  ██║██║███████╗███████╗███████╗ ║
║   ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝ ║
║                                                                ║
║          ███╗   ██╗ █████╗ ██╗   ██╗ █████╗ ██╗     ███████╗   ║
║          ████╗  ██║██╔══██╗██║   ██║██╔══██╗██║     ██╔════╝   ║
║          ██╔██╗ ██║███████║██║   ██║███████║██║     █████╗     ║
║          ██║╚██╗██║██╔══██║╚██╗ ██╔╝██╔══██║██║     ██╔══╝     ║
║          ██║ ╚████║██║  ██║ ╚████╔╝ ██║  ██║███████╗███████╗   ║
║          ╚═╝  ╚═══╝╚═╝  ╚═╝  ╚═══╝  ╚═╝  ╚═╝╚══════╝╚══════╝   ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~  \033[38;5;209m ⚓  CREATEUR  ⚓ \033[0m \033[38;5;38m   ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
        \033[1;33mOussama Benali\033[1;34m (\033[1;34mhttps://oussamabenali.vercel.app/\033[0m\033[38;5;38m)
        \033[1;33mHamed Salah\033[1;33m\033[38;5;38m
~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~\033[0m
''')

def control_player_input(computer_board, computer_fleet):
    while True:
        position_str = input("Entrez la position à attaquer (ex: A5) : ").strip().upper()
        player_attacked = parse_position(position_str)
        if player_attacked is None:
            print("Position invalide. Utilisez un format comme A5.")
            continue
        result = attack(computer_board, computer_fleet, player_attacked)
        if result in ["already attacked !", None]:
            print("Position déjà attaquée. Choisissez-en une autre.")
            continue
        return result

def control_computer_input(player_board, player_fleet, computer_attacks):
    computer_attacked = random_target(computer_attacks)
    if computer_attacked is None:
        return None, None
    attack_result = attack(player_board, player_fleet, computer_attacked)
    return attack_result, computer_attacked


def play_vs_computer(strategy="random"):
    player_board = create_board()
    computer_board = create_board()
    player_fleet = place_fleet(player_board)
    computer_fleet = place_fleet(computer_board)
    computer_targets = []
    computer_attacks = []
    display_boards(player_board, computer_board, hide_computer_ships=True)
    while True:
        print(control_player_input(computer_board, computer_fleet))
        if all(not positions for positions in computer_fleet.values()):
            os.system("cls")
            display_boards(player_board, computer_board, hide_computer_ships=False)
            print("Félicitations ! Vous avez gagné !\n")
            time.sleep(5)
            return
        time.sleep(1)
        os.system("cls")
        if strategy == "hunt_target":
            if not computer_targets:
                attack_result, computer_attacked = control_computer_input(player_board, player_fleet, computer_attacks)
                if computer_attacked is not None:
                    computer_attacks.append(computer_attacked)
                    if attack_result == "hit !":
                        computer_targets = neighbors(computer_attacked)
            else:
                computer_attacked = choose_target(computer_attacks, computer_targets)
                if computer_attacked is None:
                    computer_targets = []
                    attack_result, computer_attacked = control_computer_input(player_board, player_fleet, computer_attacks)
                    if computer_attacked is not None:
                        computer_attacks.append(computer_attacked)
                        if attack_result == "hit !":
                            computer_targets = neighbors(computer_attacked)
                else:
                    attack_result = attack(player_board, player_fleet, computer_attacked)
                    if attack_result == "hit !":
                        update_targets(attack_result, computer_attacked, computer_attacks, computer_targets)
                    elif attack_result and attack_result.startswith("sunk"):
                        pass
                    else:
                        if computer_attacked in computer_targets:
                            computer_targets.remove(computer_attacked)
                    computer_attacks.append(computer_attacked)
            display_boards(player_board, computer_board, hide_computer_ships=True)
        elif strategy == "Heuristique":
            board_score = placement_score_target(player_fleet, player_board)
            computer_attacked = best_score(board_score)
            if computer_attacked is None or computer_attacked in computer_attacks:
                computer_attacked = random_target(computer_attacks)
            if computer_attacked is None:
                display_boards(player_board, computer_board, hide_computer_ships=True)
                continue
            computer_result = attack(player_board, player_fleet, computer_attacked)
            safety = 0
            while computer_result in ["already attacked !", "Position invalide !", None] and safety < 200:
                board_score = placement_score_target(player_fleet, player_board)
                computer_attacked = best_score(board_score)
                if computer_attacked is None or computer_attacked in computer_attacks:
                    computer_attacked = random_target(computer_attacks)
                if computer_attacked is None:
                    break
                computer_result = attack(player_board, player_fleet, computer_attacked)
                safety += 1
            if computer_result not in ["already attacked !", "Position invalide !", None]:
                computer_attacks.append(computer_attacked)
            display_boards(player_board, computer_board, hide_computer_ships=True)
        else:
            attack_result, computer_attacked = control_computer_input(player_board, player_fleet, computer_attacks)
            if computer_attacked is not None:
                computer_attacks.append(computer_attacked)
            display_boards(player_board, computer_board, hide_computer_ships=True)
        if all(not positions for positions in player_fleet.values()):
            os.system("cls")
            display_boards(player_board, computer_board, hide_computer_ships=False)
            print("L'ordinateur a gagné !\n")
            time.sleep(5)
            return
        if all(not positions for positions in player_fleet.values()):
            os.system("cls")
            display_boards(player_board, computer_board, hide_computer_ships=False)
            print("L'ordinateur a gagné !\n")
            time.sleep(5)
            return


def main():
    Titel()
    while True:
        time.sleep(3)
        os.system("cls")
        print("1. Jouer contre l'ordinateur (Hunt and Target)")
        print("2. Jouer contre l'ordinateur (Aléatoire)")
        print("3. Jouer contre l'ordinateur (Heuristique)")
        print("4. Quitter")
        try :
            choice = input("Votre choix : ").strip()
            if choice == "1":
                play_vs_computer(strategy="hunt_target")
            elif choice == "2":
                play_vs_computer(strategy="random")
            elif choice == "3":
                play_vs_computer(strategy="Heuristique")
            elif choice == "4":
                os.system("cls")
                Titel()
                print("Au revoir !")
                break
            else:
                print("Choix invalide.")
        except KeyboardInterrupt:
            os.system("cls")
            Titel()
            break


main()