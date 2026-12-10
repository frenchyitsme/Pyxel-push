import pyxel
from src.constants import TILE, WIN_W, WIN_H, HUD_HEIGHT, FOOTER_HEIGHT, c
from src import sprites


#rangement des sprites
SPRITES = {
    "floor":           (sprites.FLOOR,           (0 * TILE, 0)),
    "wall":            (sprites.WALL,            (1 * TILE, 0)),
    "target":          (sprites.TARGET,          (2 * TILE, 0)),
    "crate":           (sprites.CRATE,           (3 * TILE, 0)),
    "crate_on_target": (sprites.CRATE_ON_TARGET, (4 * TILE, 0)),
    "player_down":     (sprites.PLAYER_DOWN,     (5 * TILE, 0)),
    "player_up":       (sprites.PLAYER_UP,       (6 * TILE, 0)),
    "player_left":     (sprites.PLAYER_LEFT,     (7 * TILE, 0)),
    "player_right":    (sprites.PLAYER_RIGHT,    (8 * TILE, 0)),
}

#les caractères qui représentes les cibles
TARGETS = (".", "+")

#myouise en place des sprites dans la banques
def load_sprites():
        for dessin, (u, v) in SPRITES.values():
        pyxel.images[0].set(u, v, dessin)


def draw_sprite(nom, x, y, transparent=True):
    u, v = SPRITES[nom][1]
    if transparent:
        pyxel.blt(x, y, 0, u, v, TILE, TILE, c("transparent"))
    else:
        pyxel.blt(x, y, 0, u, v, TILE, TILE)


#centrer la grille
def grid_offset(grid):
    rows = len(grid)
    cols = max(len(row) for row in grid)
    zone_h = WIN_H - HUD_HEIGHT - FOOTER_HEIGHT
    ox = (WIN_W - cols * TILE) // 2
    oy = HUD_HEIGHT + (zone_h - rows * TILE) // 2
    return ox, oy


def draw_tile(char, x, y):
    if char == "#":
        draw_sprite("wall", x, y, transparent=False)
        return
    draw_sprite("floor", x, y, transparent=False)
    if char in TARGETS:
        draw_sprite("target", x, y)
    elif char == "$":
        draw_sprite("crate", x, y)
    elif char == "*":
        draw_sprite("crate_on_target", x, y)

#les differents visuels du joueur selon la position
def draw_player(grid, player_x, player_y, direction):
    ox, oy = grid_offset(grid)
    nom = "player_" + direction
    draw_sprite(nom, ox + player_x * TILE, oy + player_y * TILE)


def draw_grid(grid):
    ox, oy = grid_offset(grid)
    for row, line in enumerate(grid):
        for col, char in enumerate(line):
            draw_tile(char, ox + col * TILE, oy + row * TILE)