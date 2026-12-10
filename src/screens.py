import pyxel
from src.constants import WIN_W, WIN_H, c

#text centrer horizontalement
def texte_centre(y, texte, couleur):
    x = (WIN_W - len(texte) * 4) // 2
    pyxel.text(x, y, texte, couleur)

#fait clignotter un text
def clignote():
    return (pyxel.frame_count // 15) % 2 == 0

#fenetre supperposer avec bravo tu as ganer
def draw_win_message():
    largeur = 150
    hauteur = 50
    x = (WIN_W - largeur) // 2
    y = (WIN_H - hauteur) // 2

    pyxel.rect(x, y, largeur, hauteur, c("noir"))
    pyxel.rect(x + 2, y + 2, largeur - 4, hauteur - 4, c("bleu_moyen"))
    pyxel.rect(x + 2, y + 2, largeur - 4, 3, c("bleu_clair"))

    texte_centre(y + 15, "BRAVO TU AS GAGNÉ !", c("jaune"))
    if clignote():
        texte_centre(y + 32, "ENTRÉE POUR CONTINUER", c("blanc"))

#ecran final quand tout les niveaux sont réussi
def draw_victory():
    pyxel.cls(c("bleu_nuit"))

     #Victoire écrit 3x en couleurs décalées
    for dx, couleur in ((0, "turquoise"), (2, "magenta"), (1, "jaune")):
        x = (WIN_W - len("VICTOIRE !") * 4) // 2 + dx
        pyxel.text(x, 60, "VICTOIRE !", c(couleur))

    texte_centre(90, "TU AS FINI LE JEU", c("blanc"))

    if clignote():
        texte_centre(150, "ENTRÉE POUR REVENIR AU MENU", c("gris"))
