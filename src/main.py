
import pyxel
from constants import WIN_W, WIN_H, FPS, COULEURS
from ui.renderer import load_sprites
from lib.levels import LevelManager
from ui.menu import Menu
from ui.level_select import LevelSelect
from game.game import Game
from ui.screens import draw_win_message, draw_victory
from lib.leaderboard import LeaderBoard

def clic():
    return pyxel.btnp(pyxel.KEY_RETURN) or pyxel.btnp(pyxel.KEY_SPACE)


class App:

    #Pour qu'on revienne au menu et pas tout quitter

    def __init__(self):
        pyxel.init(WIN_W, WIN_H, title="Pyxel Push", fps=FPS,
                   quit_key=pyxel.KEY_NONE)
        pyxel.colors[:] = list(COULEURS.values())
        load_sprites()

        self.level_manager = LevelManager()
        self.menu = Menu()
        self.level_select = LevelSelect(self.level_manager)
        self.game = Game(self.level_manager)
        self.leaderboard = LeaderBoard()

        
        self.etat = "menu"

        pyxel.run(self.update, self.draw)

    def update(self):
        if self.etat == "menu":
            action = self.menu.update()
            if action == "play":
                self.game.start(0)
                self.etat = "jeu"
            elif action == "levels":
                self.etat = "choix_niveau"
            elif action == "quit" or pyxel.btnp(pyxel.KEY_ESCAPE):
                pyxel.quit()

        elif self.etat == "choix_niveau":
            action = self.level_select.update()
            if action == "jouer":
                self.game.start(self.level_select.selected)
                self.etat = "jeu"
            elif action == "retour":
                self.etat = "menu"

        elif self.etat == "jeu":
            action = self.game.update()
            if action == "gagne":
                self.leaderboard.record_score(self.game.index, self.game.moves)
                self.etat = "gagne"
            elif action == "menu":
                self.etat = "menu"

        elif self.etat == "gagne":
            if clic():
                if self.game.is_last_level():
                    self.etat = "victoire"
                else:
                    self.game.start(self.game.index + 1)
                    self.etat = "jeu"

        elif self.etat == "victoire":
            if clic():
                self.etat = "menu"

    def draw(self):
        if self.etat == "menu":
            self.menu.draw()
        elif self.etat == "choix_niveau":
            self.level_select.draw()
        elif self.etat == "jeu":
            self.game.draw()
        elif self.etat == "gagne":
            self.game.draw()
            draw_win_message()
        elif self.etat == "victoire":
            draw_victory()


App()
