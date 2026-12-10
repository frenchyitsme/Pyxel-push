import pyxel

fichier = open("niveau1.txt", "r")
carte_texte = fichier.read()


lignes = carte_texte.splitlines()
nouvelle_carte = []

# conversion des caracteres en valeurs numeriques

for y in range(len(lignes)):
    nouvelle_ligne = []
    for x in range(len(lignes[y])):
        caractere = lignes[y][x]
        if caractere == " ":
            nouvelle_ligne.append(0)
        elif caractere == "#":
            nouvelle_ligne.append(1)
        elif caractere == "$":
            nouvelle_ligne.append(2)
        elif caractere == ".":
            nouvelle_ligne.append(3)
        elif caractere == "@":
            joueur_x = x 
            joueur_y = y    
            nouvelle_ligne.append(0)
    nouvelle_carte.append(nouvelle_ligne)


# Creation de la carte
# 0 = sol, 1 = mur, 2 = caisse, 3 = cible , 0 = joueur

carte = nouvelle_carte
for ligne in carte:
    print(ligne)

rows = len(carte)
cols = len(carte[0])    
print("Nombre de lignes :", rows)
print("Nombre de colonnes :", cols)


taille_case = 16
coups = 0

# Creation de la fenetre
pyxel.init(144, 144 , title="Sokoban")


# Deplacement du joueur
def update():

    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    global joueur_x, joueur_y

# Deplacement du joueur vers la droite
    
    if pyxel.btnp(pyxel.KEY_RIGHT):
        if carte[joueur_y][joueur_x + 1] == 0 or carte[joueur_y][joueur_x + 1] == 3:
            joueur_x = joueur_x + 1

# joueur pousse la caisse       
    
        elif carte[joueur_y][joueur_x + 1] == 2:
            if carte[joueur_y][joueur_x + 2] == 0:
                carte[joueur_y][joueur_x + 2] = 2
                carte[joueur_y][joueur_x + 1] = 0
                joueur_x = joueur_x + 1

            elif carte[joueur_y][joueur_x + 2] == 3:
                    carte[joueur_y][joueur_x + 2] = 4
                    carte[joueur_y][joueur_x + 1] = 0
                    joueur_x = joueur_x + 1

# deplacement du joueur vers la gauche
    
    elif pyxel.btnp(pyxel.KEY_LEFT):
        if carte[joueur_y][joueur_x - 1] == 0 or carte[joueur_y][joueur_x - 1] == 3:
            joueur_x = joueur_x - 1

# joueur pousse la caisse

        elif carte[joueur_y][joueur_x - 1] == 2:
            if carte[joueur_y][joueur_x - 2] == 0:
                carte[joueur_y][joueur_x - 2] = 2
                carte[joueur_y][joueur_x - 1] = 0
                joueur_x = joueur_x - 1

            elif carte[joueur_y][joueur_x - 2] == 3:
                carte[joueur_y][joueur_x - 2] = 4
                carte[joueur_y][joueur_x - 1] = 0
                joueur_x = joueur_x - 1

            

# deplacement du joueur vers le haut

    elif pyxel.btnp(pyxel.KEY_UP):
        if carte[joueur_y - 1][joueur_x] == 0 or carte[joueur_y - 1][joueur_x] == 3:
            joueur_y = joueur_y - 1

# joueur pousse la caisse

        elif carte[joueur_y - 1][joueur_x] == 2:
            if carte[joueur_y - 2][joueur_x] == 0:
                carte[joueur_y - 2][joueur_x] = 2
                carte[joueur_y - 1][joueur_x] = 0
                joueur_y = joueur_y - 1

            elif carte[joueur_y - 2][joueur_x] == 3:
                carte[joueur_y - 2][joueur_x] = 4
                carte[joueur_y - 1][joueur_x] = 0
                joueur_y = joueur_y - 1

# deplacement du joueur vers le bas

    elif pyxel.btnp(pyxel.KEY_DOWN):
        if carte[joueur_y + 1][joueur_x] == 0 or carte[joueur_y + 1][joueur_x] == 3:
            joueur_y = joueur_y + 1

        

# joueur pousse la caisse            

        elif carte[joueur_y + 1][joueur_x] == 2:
            if carte[joueur_y + 2][joueur_x] == 0:
                carte[joueur_y + 2][joueur_x] = 2
                carte[joueur_y + 1][joueur_x] = 0
                joueur_y = joueur_y + 1

            elif carte[joueur_y + 2][joueur_x] == 3:
                carte[joueur_y + 2][joueur_x] = 4
                carte[joueur_y + 1][joueur_x] = 0
                joueur_y = joueur_y + 1

    
# Affichage du jeu
def draw():
    pyxel.cls(0)

    for y in range(len(carte)):
        for x in range(len(carte[y])):

            # murs
            if carte[y][x] == 1:
                pyxel.rect(x * 16, y * 16, 16, 16, 5)

            #  sol
            elif carte[y][x] == 0:
                pyxel.rect(x * 16, y * 16, 16, 16, 7)

            #  caisse
            elif carte[y][x] == 2:
                pyxel.rect(x * 16, y * 16, 16, 16, 4)

            #  cible
            elif carte[y][x] == 3:
                pyxel.rect(x * 16, y * 16, 16, 16, 11)   

    # joueur
    pyxel.rect(joueur_x * 16, joueur_y * 16, 16, 16, 8)


# Lancement du jeu
pyxel.run(update, draw)