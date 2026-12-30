# Bataille Navale

Programme de bataille navale en Python avec trois stratégies pour l'ordinateur :
- **Aléatoire** : tirs au hasard.
- **Hunt and Target** : recherche ciblée autour des touches.
- **Heuristique** : probabilités de placement des navires.

## Lancement

Depuis le dossier `Bataille navale/` :

```bash
python main.py
```

Nécessite Python 3. Aucune bibliothèque externe requise (numpy retiré du code).

## Menu

1. Jouer contre l'ordinateur (Hunt and Target)
2. Jouer contre l'ordinateur (Aléatoire)
3. Jouer contre l'ordinateur (Heuristique)
4. Quitter

## Déroulement

- Votre flotte est placée automatiquement.
- À votre tour, saisissez une position (ex: `A5`) pour attaquer la flotte adverse.
- L'ordinateur riposte ensuite.
- Le premier à couler tous les navires ennemis gagne.

## Fichiers

- `main.py` : boucle de jeu et interface.
- `board.py` : plateau, placement, attaques, affichage.
- `ai.py` : stratégie Hunt and Target.
- `benchmark.py` : stratégie Heuristique (score de placement).
