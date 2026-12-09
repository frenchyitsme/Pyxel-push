"""Chargement des niveaux de Sokoban depuis des fichiers texte.

Représentation interne d'un niveau (le "state") :
    - "grid"   : liste de listes, grid[y][x] -> '#' (mur), '.' (cible) ou ' ' (sol).
                 Ne contient que le décor, qui ne bouge jamais.
    - "player" : tuple (x, y), position du joueur.
    - "boxes"  : ensemble (set) de tuples (x, y), positions des caisses.
    - "moves"  : nombre de coups joués (0 au chargement).
"""

import os

# Dossier racine du projet (PyxelPush/), calculé à partir de ce fichier :
# les chemins marchent quel que soit le dossier d'où on lance le jeu.
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS_DIR = os.path.join(PROJECT_DIR, "levels")

# Liste des niveaux, dans l'ordre où ils sont joués.
LEVELS = [
    os.path.join(LEVELS_DIR, "level1.txt"),
    os.path.join(LEVELS_DIR, "level2.txt"),
    os.path.join(LEVELS_DIR, "level3.txt"),
    os.path.join(LEVELS_DIR, "level4.txt"),
]

# Caractères du format standard Sokoban
WALL = "#"
FLOOR = " "
TARGET = "."
BOX = "$"
BOX_ON_TARGET = "*"
PLAYER = "@"
PLAYER_ON_TARGET = "+"

VALID_CHARS = {WALL, FLOOR, TARGET, BOX, BOX_ON_TARGET, PLAYER, PLAYER_ON_TARGET}


def lire_fichier(chemin):
    """Renvoie la liste des lignes du fichier (sans les lignes vides de fin)."""
    with open(chemin, encoding="utf-8") as f:
        lignes = f.read().splitlines()
    # On retire les lignes vides en fin de fichier
    while lignes and lignes[-1].strip() == "":
        lignes.pop()
    return lignes


def case_decor(caractere):
    """Renvoie le décor fixe d'une case : mur, cible ou sol."""
    if caractere == WALL:
        return WALL
    if caractere in (TARGET, BOX_ON_TARGET, PLAYER_ON_TARGET):
        return TARGET
    return FLOOR


def compter_cibles(grid):
    """Compte le nombre de cibles dans la grille."""
    total = 0
    for rangee in grid:
        total += rangee.count(TARGET)
    return total


def construire_state(lignes, nom="niveau"):
    """Transforme les lignes de texte d'un niveau en state."""
    largeur = max(len(ligne) for ligne in lignes)

    grid = []
    boxes = set()
    player = None

    for y, ligne in enumerate(lignes):
        # Les lignes plus courtes sont complétées avec du sol
        ligne = ligne.ljust(largeur)
        rangee = []

        for x, caractere in enumerate(ligne):
            if caractere not in VALID_CHARS:
                raise ValueError(f"{nom} : caractère inconnu {caractere!r} en ({x}, {y})")

            if caractere in (PLAYER, PLAYER_ON_TARGET):
                if player is not None:
                    raise ValueError(f"{nom} : plusieurs joueurs dans le niveau")
                player = (x, y)

            if caractere in (BOX, BOX_ON_TARGET):
                boxes.add((x, y))

            rangee.append(case_decor(caractere))

        grid.append(rangee)

    # Vérifications : le niveau doit être jouable
    if player is None:
        raise ValueError(f"{nom} : aucun joueur (@ ou +) dans le niveau")
    nb_cibles = compter_cibles(grid)
    if nb_cibles != len(boxes):
        raise ValueError(f"{nom} : {len(boxes)} caisses mais {nb_cibles} cibles")
    if nb_cibles == 0:
        raise ValueError(f"{nom} : aucune cible dans le niveau")

    return {
        "grid": grid,
        "player": player,
        "boxes": boxes,
        "moves": 0,
    }


def charger_niveau(chemin):
    """Lit un fichier de niveau et renvoie son state tout neuf.

    Sert aussi pour le reset (touche R) : il suffit de recharger le même fichier.
    """
    lignes = lire_fichier(chemin)
    if not lignes:
        raise ValueError(f"{chemin} : fichier vide")
    return construire_state(lignes, nom=os.path.basename(chemin))


def nombre_niveaux():
    """Nombre total de niveaux (pour afficher 'Niveau 2/3')."""
    return len(LEVELS)


def afficher_state(state):
    """Affiche un state dans le terminal (pratique pour déboguer)."""
    for y, rangee in enumerate(state["grid"]):
        ligne = ""
        for x, decor in enumerate(rangee):
            if (x, y) == state["player"]:
                ligne += PLAYER_ON_TARGET if decor == TARGET else PLAYER
            elif (x, y) in state["boxes"]:
                ligne += BOX_ON_TARGET if decor == TARGET else BOX
            else:
                ligne += decor
        print(ligne)
    print(f"joueur : {state['player']}  caisses : {sorted(state['boxes'])}  coups : {state['moves']}")


if __name__ == "__main__":
    for i, chemin in enumerate(LEVELS):
        print(f"--- Niveau {i + 1}/{nombre_niveaux()} ---")
        afficher_state(charger_niveau(chemin))
        print()

