import pyxel
from src.constants import WIN_W, WIN_H, c


#titre dessiner en pixel
TITRE_PYXEL = [
    "####  #   # #   # ##### #    ",
    "#   #  # #   # #  #     #    ",
    "####    #     #   ####  #    ",
    "#       #    # #  #     #    ",
    "#       #   #   # ##### #####",
]

TITRE_PUSH = [
    "####  #   #  #### #   #",
    "#   # #   # #     #   #",
    "####  #   #  ###  #####",
    "#     #   #     # #   #",
    "#      ###  ####  #   #",
]
#taille du pyxel
TAILLE = 4 

#tritre dessiner et centrer
def draw_titre(dessin, y, couleur):
    largeur = len(dessin[0]) * TAILLE
    x_depart = (WIN_W - largeur) // 2

    for ligne in range(len(dessin)):
        for colonne in range(len(dessin[ligne])):
            if dessin[ligne][colonne] == "#":
                x = x_depart + colonne * TAILLE
                pyxel.rect(x, y + ligne * TAILLE, TAILLE, TAILLE, couleur)


class Menu:

    def __init__(self):
        self.options = ["JOUER", "NIVEAUX", "QUITTER"]
        self.selected = 0

    def update(self):
        if pyxel.btnp(pyxel.KEY_UP):
            self.selected = (self.selected - 1) % len(self.options)

        if pyxel.btnp(pyxel.KEY_DOWN):
            self.selected = (self.selected + 1) % len(self.options)

        if pyxel.btnp(pyxel.KEY_RETURN):
            if self.selected == 0:
                return "play"
            elif self.selected == 1:
                return "levels"
            elif self.selected == 2:
                return "quit"

        return None

    def draw_bouton(self, y, texte, selectionne):
        largeur = 120
        hauteur = 20
        x = (WIN_W - largeur) // 2

        if selectionne:
            couleur = c("turquoise")
            reflet = c("vert_eau")
        else:
            couleur = c("bleu_moyen")
            reflet = c("bleu_clair")

        pyxel.rect(x, y, largeur, hauteur, c("noir"))
        pyxel.rect(x + 2, y + 2, largeur - 4, hauteur - 4, couleur)
        pyxel.rect(x + 2, y + 2, largeur - 4, 3, reflet)

        tx = x + (largeur - len(texte) * 4) // 2
        ty = y + 7
        pyxel.text(tx + 1, ty + 1, texte, c("noir"))
        pyxel.text(tx, ty, texte, c("jaune"))

        if selectionne:
            pyxel.text(x - 10, ty, ">", c("jaune"))
            pyxel.text(x + largeur + 6, ty, "<", c("jaune"))

    def draw(self):
        pyxel.cls(c("bleu_nuit"))

        #effet visuel du titre
        draw_titre(TITRE_PYXEL, 12, c("magenta"))
        draw_titre(TITRE_PUSH, 38, c("magenta"))
        draw_titre(TITRE_PYXEL, 10, c("jaune"))
        draw_titre(TITRE_PUSH, 36, c("jaune"))

        for i in range(len(self.options)):
            y = 65 + i * 28
            self.draw_bouton(y, self.options[i], i == self.selected)

        aide = "HAUT/BAS: CHOISIR  ENTREE: OK"
        pyxel.text((WIN_W - len(aide) * 4) // 2, WIN_H - 12, aide, c("blanc"))