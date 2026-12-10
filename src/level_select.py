import pyxel
from src.constants import WIN_W, WIN_H, c

#ecran niveaux
class LevelSelect:
#nbr de carré de niveaux par ligne, taille du carré et espace entre les differents carrés
    COLONNES = 5
    TAILLE = 28
    ESPACE = 8

#quel niveau il commence
    def __init__(self, level_manager):
        self.level_manager = level_manager
        self.selected = 0

#retour de commande
    def update(self):

        total = self.level_manager.get_count()

        if pyxel.btnp(pyxel.KEY_LEFT):
            self.selected = (self.selected - 1) % total
        if pyxel.btnp(pyxel.KEY_RIGHT):
            self.selected = (self.selected + 1) % total
        if pyxel.btnp(pyxel.KEY_UP) and self.selected - self.COLONNES >= 0:
            self.selected -= self.COLONNES
        if pyxel.btnp(pyxel.KEY_DOWN) and self.selected + self.COLONNES < total:
            self.selected += self.COLONNES

        if pyxel.btnp(pyxel.KEY_RETURN):
            return "jouer"
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            return "retour"
        return None

    def draw(self):
        pyxel.cls(c("bleu_nuit"))

        titre = "CHOISIS UN NIVEAU"
        x = (WIN_W - len(titre) * 4) // 2
        pyxel.text(x + 1, 13, titre, c("magenta"))
        pyxel.text(x, 12, titre, c("jaune"))

        # Nom du niveaux
        nom = self.level_manager.levels[self.selected]["name"].upper()
        pyxel.text((WIN_W - len(nom) * 4) // 2, 28, nom, c("vert_eau"))

        #Les cases numéroté
        largeur_totale = self.COLONNES * self.TAILLE + (self.COLONNES - 1) * self.ESPACE
        x0 = (WIN_W - largeur_totale) // 2
        y0 = 46

        for i in range(self.level_manager.get_count()):
            colonne = i % self.COLONNES
            ligne = i // self.COLONNES
            x = x0 + colonne * (self.TAILLE + self.ESPACE)
            y = y0 + ligne * (self.TAILLE + self.ESPACE)

            if i == self.selected:
                pyxel.rect(x - 2, y - 2, self.TAILLE + 4, self.TAILLE + 4, c("jaune"))
                couleur = c("turquoise")
            else:
                couleur = c("bleu_moyen")

            pyxel.rect(x, y, self.TAILLE, self.TAILLE, couleur)
            numero = str(i + 1)
            tx = x + (self.TAILLE - len(numero) * 4) // 2
            ty = y + (self.TAILLE - 5) // 2
            pyxel.text(tx, ty, numero, c("blanc"))

        aide = "FLECHES: CHOISIR  ENTREE: JOUER  ECHAP: RETOUR"
        pyxel.text((WIN_W - len(aide) * 4) // 2, WIN_H - 12, aide, c("blanc"))
