TILE = 16
WIN_W = 256
WIN_H = 200
FPS = 30

HUD_HEIGHT = 16
FOOTER_HEIGHT = 12
LEVEL_COMPLETE_FRAMES = 3 * FPS


COULEURS = {
    "noir":            0x000000,
    "bleu_tres_clair": 0xA9C1FF,
    "beige":           0xEDC7B0,
    "jaune":           0xE9C35B,
    "orange":          0xD38441,
    "bordeaux":        0x8B4852,
    "magenta":         0xD4186C,
    "bleu_clair":      0x7696DE,
    "bleu_nuit":       0x2B335F,
    "bleu_moyen":      0x395C98,
    "gris":            0xA3A3A3,
    "rose":            0xFF9798,
    "turquoise":       0x19959C,
    "blanc":           0xEEEEEE,
    "vert_eau":        0x70C6A9,
    "transparent":     0xFF00FF,
}

#Nom des couleurs
def c(nom):
    return list(COULEURS).index(nom)

