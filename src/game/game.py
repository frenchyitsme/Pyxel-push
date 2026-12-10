import pyxel
from constants import c
from ui.renderer import draw_grid, draw_player, TARGETS
from ui.hud import draw_hud


class Game:
    """Gère UNE partie : la grille, le joueur, les déplacements."""

    def __init__(self, level_manager):
        self.level_manager = level_manager
        self.index = 0          # numéro du niveau en cours (0 = premier)
        self.grid = []
        self.player_x = 0
        self.player_y = 0
        self.moves = 0
        self.direction = "down"     # le personnage regarde vers le bas

    def start(self, index):
        """Charge le niveau numéro `index` et remet les coups à zéro."""
        self.index = index
        self.grid, self.player_x, self.player_y = self.level_manager.load(index)
        # On enlève le "@" de la grille : le joueur est dessiné à part
        self.grid[self.player_y][self.player_x] = " "
        self.moves = 0
        self.direction = "down"

    def is_last_level(self):
        return self.index == self.level_manager.get_count() - 1

    def get_cell(self, x, y):
        """Renvoie le caractère de la case (x, y).
        En dehors de la grille, on fait comme si c'était un mur."""
        if y < 0 or y >= len(self.grid):
            return "#"
        if x < 0 or x >= len(self.grid[y]):
            return "#"
        return self.grid[y][x]

    def try_move(self, dx, dy):
        """Essaie de déplacer le joueur de (dx, dy)."""
        x1 = self.player_x + dx       # case juste devant le joueur
        y1 = self.player_y + dy
        x2 = x1 + dx                  # case encore derrière (pour la caisse)
        y2 = y1 + dy

        devant = self.get_cell(x1, y1)

        # 1) Un mur : on ne bouge pas
        if devant == "#":
            return

        # 2) Une caisse : on essaie de la pousser
        if devant in ("$", "*"):
            derriere = self.get_cell(x2, y2)

            # La caisse ne peut aller que sur du sol vide ou une cible
            if derriere != " " and derriere not in TARGETS:
                return

            # La case que la caisse quitte redevient sol ou cible
            if devant == "*":
                self.grid[y1][x1] = "."
            else:
                self.grid[y1][x1] = " "

            # La case où arrive la caisse
            if derriere in TARGETS:
                self.grid[y2][x2] = "*"
            else:
                self.grid[y2][x2] = "$"

        # 3) Le joueur avance
        self.player_x = x1
        self.player_y = y1
        self.moves += 1

    def is_won(self):
        """Gagné s'il ne reste plus aucune caisse "$" hors d'une cible."""
        for row in self.grid:
            if "$" in row:
                return False
        return True

    # Deplacement du joueur
    def update(self):
        if pyxel.btnp(pyxel.KEY_R):
            self.start(self.index)
        if pyxel.btnp(pyxel.KEY_Q):
            return "menu"
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            return "menu"

    # Deplacement du joueur vers la droite
        
        if pyxel.btnp(pyxel.KEY_RIGHT):
            if self.grid[self.player_y][self.player_x + 1] == " " or self.grid[self.player_y][self.player_x + 1] == ".":
                self.moves += 1
                self.direction = "right"
                self.player_x = self.player_x + 1

    # joueur pousse la caisse       
        
            elif self.grid[self.player_y][self.player_x + 1] == "$":
                if self.grid[self.player_y][self.player_x + 2] == " ":
                    self.grid[self.player_y][self.player_x + 2] = "$"
                    self.grid[self.player_y][self.player_x + 1] = " "
                    self.moves += 1
                    self.direction = "right"
                    self.player_x = self.player_x + 1

                elif self.grid[self.player_y][self.player_x + 2] == ".":
                        self.grid[self.player_y][self.player_x + 2] = "*"
                        self.grid[self.player_y][self.player_x + 1] = " " 
                        self.moves += 1
                        self.direction = "right"
                        self.player_x = self.player_x + 1

    # deplacement du joueur vers la gauche
        
        elif pyxel.btnp(pyxel.KEY_LEFT):
            if self.grid[self.player_y][self.player_x - 1] == " " or self.grid[self.player_y][self.player_x - 1] == ".":
                self.moves += 1
                self.direction = "left"
                self.player_x = self.player_x - 1

    # joueur pousse la caisse

            elif self.grid[self.player_y][self.player_x - 1] == "$":
                if self.grid[self.player_y][self.player_x - 2] == " ":
                    self.grid[self.player_y][self.player_x - 2] = "$"
                    self.grid[self.player_y][self.player_x - 1] = " "
                    self.direction = "left"
                    self.moves += 1
                    self.player_x = self.player_x - 1

                elif self.grid[self.player_y][self.player_x - 2] == ".":
                    self.grid[self.player_y][self.player_x - 2] = "*"
                    self.grid[self.player_y][self.player_x - 1] = " "
                    self.direction = "left"
                    self.moves += 1
                    self.player_x = self.player_x - 1


    # deplacement du joueur vers le haut

        elif pyxel.btnp(pyxel.KEY_UP):
            if self.grid[self.player_y - 1][self.player_x] == " " or self.grid[self.player_y - 1][self.player_x] == ".":
                self.moves += 1
                self.direction = "up"
                self.player_y = self.player_y - 1

    # joueur pousse la caisse

            elif self.grid[self.player_y - 1][self.player_x] == "$":
                if self.grid[self.player_y - 2][self.player_x] == " ":
                    self.grid[self.player_y - 2][self.player_x] = "$"
                    self.grid[self.player_y - 1][self.player_x] = " "
                    self.moves += 1
                    self.direction = "up"
                    self.player_y = self.player_y - 1

                elif self.grid[self.player_y - 2][self.player_x] == ".":
                    self.grid[self.player_y - 2][self.player_x] = "*"
                    self.grid[self.player_y - 1][self.player_x] = " "
                    self.moves += 1
                    self.direction = "up"
                    self.player_y = self.player_y - 1

    # deplacement du joueur vers le bas

        elif pyxel.btnp(pyxel.KEY_DOWN):
            if self.grid[self.player_y + 1][self.player_x] == " " or self.grid[self.player_y + 1][self.player_x] == ".":
                self.moves += 1
                self.direction = "down"
                self.player_y = self.player_y + 1

    # joueur pousse la caisse            

            elif self.grid[self.player_y + 1][self.player_x] == "$":
                if self.grid[self.player_y + 2][self.player_x] == " ":
                    self.grid[self.player_y + 2][self.player_x] = "$"
                    self.grid[self.player_y + 1][self.player_x] = " "
                    self.moves += 1
                    self.direction = "down"
                    self.player_y = self.player_y + 1

                elif self.grid[self.player_y + 2][self.player_x] == ".":
                    self.grid[self.player_y + 2][self.player_x] = "*"
                    self.grid[self.player_y + 1][self.player_x] = " "
                    self.moves += 1
                    self.direction = "down"
                    self.player_y = self.player_y + 1

        if self.is_won():
            return "gagne"

        return None

    def draw(self):
        pyxel.cls(c("noir"))
        draw_grid(self.grid)
        draw_player(self.grid, self.player_x, self.player_y,
                    self.direction)
        draw_hud(self.index + 1, self.level_manager.get_count(), self.moves)