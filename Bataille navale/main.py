SIZE = 10            
WATER = "~"             
SHIP = "B"               
HIT = "X"             
MISS = "O"
LETTERS = "ABCDEFGHIJ"

SHIP_SIZES = {
    "Porte-avions": [],
    "Croiseur": [],
    "Destroyer 1": [],
    "Destroyer 2": [],
    "Torpilleur": [],
}


def create_board():
    return [[WATER] * SIZE for _ in range(SIZE)]



def main():
    while True:
        print("\n===== BATAILLE NAVALE =====")
        print("1. Jouer contre l'ordinateur")
        print("2. Quitter")
        choice = input("Votre choix : ").strip()
        if choice == "1":
            print("Fonctionnalité de jeu contre l'ordinateur non encore implémentée.")
        elif choice == "2":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


main()