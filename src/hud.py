import pyxel
from src.constants import WIN_W, WIN_H, HUD_HEIGHT, FOOTER_HEIGHT, c


def draw_hud(level, total_levels, moves):
    # Bande du haut
    pyxel.rect(0, 0, WIN_W, HUD_HEIGHT, c("bleu_nuit"))
    pyxel.line(0, HUD_HEIGHT - 1, WIN_W, HUD_HEIGHT - 1, c("turquoise"))
    pyxel.text(6, 5, f"NIVEAU {level}/{total_levels}", c("jaune"))
    texte = f"COUPS: {moves}"
    pyxel.text(WIN_W - len(texte) * 4 - 6, 5, texte, c("blanc"))

    # Bande du bas : rappel des commandes
    y = WIN_H - FOOTER_HEIGHT
    pyxel.rect(0, y, WIN_W, FOOTER_HEIGHT, c("bleu_nuit"))
    commandes = "FLECHES: BOUGER   R: RECOMMENCER   ECHAP: QUITTER"
    pyxel.text((WIN_W - len(commandes) * 4) // 2, y + 4, commandes, c("gris"))