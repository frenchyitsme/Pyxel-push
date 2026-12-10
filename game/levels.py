"""Chargement des niveaux de Sokoban depuis des fichiers texte.

Représentation interne d'un niveau (le "state") :
    - "grid"   : liste de listes, grid[y][x] -> '#' (mur), '.' (cible) ou ' ' (sol).
                 Ne contient que le décor, qui ne bouge jamais.
    - "player" : tuple (x, y), position du joueur.
    - "boxes"  : ensemble (set) de tuples (x, y), positions des caisses.
    - "moves"  : nombre de coups jouées (0 au chargement).
"""

import os

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS_DIR = os.path.join(PROJECT_DIR, "levels")

LEVELS = [
    os.path.join(LEVELS_DIR, "level1.txt"),
    os.path.join(LEVELS_DIR, "level2.txt"),
    os.path.join(LEVELS_DIR, "level3.txt"),
    os.path.join(LEVELS_DIR, "level4.txt"),
    os.path.join(LEVELS_DIR, "level5.txt"),
]


WALL = "#"
FLOOR = " "
TARGET = "."
BOX = "$"
BOX_ON_TARGET = "*"
PLAYER = "@"
PLAYER_ON_TARGET = "+"

VALID_CHARS = {WALL, FLOOR, TARGET, BOX, BOX_ON_TARGET, PLAYER, PLAYER_ON_TARGET}


def read_file(path):
    """Renvoie la liste des lignes du fichier (sans les lignes vide de fin)."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    
    while lines and lines[-1].strip() == "":
        lines.pop()
    return lines


def terrain_of(char):
    """Renvoie le décor fixe d'une case : mur, cible ou sol."""
    if char == WALL:
        return WALL
    if char in (TARGET, BOX_ON_TARGET, PLAYER_ON_TARGET):
        return TARGET
    return FLOOR


def count_targets(grid):
    """Compte le nombre de cibles dans la grille."""
    total = 0
    for row in grid:
        total += row.count(TARGET)
    return total


def build_state(lines, name="niveau"):
    """Transforme les lignes de texte d'un niveau en state."""
    width = max(len(line) for line in lines)

    grid = []
    boxes = set()
    player = None

    for y, line in enumerate(lines):

        line = line.ljust(width)
        row = []

        for x, char in enumerate(line):
            if char not in VALID_CHARS:
                raise ValueError(f"{name} :  unkown char {char!r} en ({x}, {y})")

            if char in (PLAYER, PLAYER_ON_TARGET):
                if player is not None:
                    raise ValueError(f"{name} : multi players in the level")
                player = (x, y)

            if char in (BOX, BOX_ON_TARGET):
                boxes.add((x, y))

            row.append(terrain_of(char))

        grid.append(row)

   
    if player is None:
        raise ValueError(f"{name} : no players (@ ou +) in the level")
    target_count = count_targets(grid)
    if target_count != len(boxes):
        raise ValueError(f"{name} : {len(boxes)} boxes but {target_count} target")
    if target_count == 0:
        raise ValueError(f"{name} : no target in the level")

    return {
        "grid": grid,
        "player": player,
        "boxes": boxes,
        "moves": 0,
    }


def load_level(path):
    """Lit un fichier de niveau et renvoie son state tout neuf.

    Sert aussi pour le reset (touche R) : il suffit de recharger le même fichier.
    """
    lines = read_file(path)
    if not lines:
        raise ValueError(f"{path} : empty file")
    return build_state(lines, name=os.path.basename(path))


def level_count():
    """Nombre total de niveaux (pour afficher 'Niveau 2/3')."""
    return len(LEVELS)


def print_level(state):
    """Affiche un state dans le terminal (pratique pour déboguer)."""
    for y, row in enumerate(state["grid"]):
        line = ""
        for x, terrain in enumerate(row):
            if (x, y) == state["player"]:
                line += PLAYER_ON_TARGET if terrain == TARGET else PLAYER
            elif (x, y) in state["boxes"]:
                line += BOX_ON_TARGET if terrain == TARGET else BOX
            else:
                line += terrain
        print(line)
    print(f"player : {state['player']}  boxes : {sorted(state['boxes'])}  moves : {state['moves']}")


if __name__ == "__main__":
    for i, path in enumerate(LEVELS):
        print(f"--- Level {i + 1}/{level_count()} ---")
        print_level(load_level(path))
        print()

