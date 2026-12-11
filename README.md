# Pyxel Push

> *Pousse d'abord, réfléchis après.*

Pyxel Push est un Sokoban écrit en Python avec le moteur rétro [Pyxel](https://github.com/kitao/pyxel).
Vu de dessus, le joueur incarne un manutentionnaire qui doit ranger toutes les caisses sur les cibles.
Il ne peut que pousser une caisse à la fois : jamais tirer, jamais en pousser deux d'un coup.

Le jeu propose 5 niveaux enchaînés, un écran titre, un écran de sélection des niveaux, un compteur de coups,
un leaderboard qui garde le meilleur score de chaque niveau, et un écran de fin.

---

## Installation

### Prérequis

- Python 3.8 ou plus récent
- `pip`

### Étapes

```bash
# 1. Récupérer le projet
git clone https://github.com/<votre-login>/PyxelPush.git
cd PyxelPush

# 2. (Optionnel) Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate

# 3. Installer Pyxel
pip install pyxel
```

### Lancer le jeu

Depuis la racine du projet :

```bash
python src/main.py
```

---

## Commandes

### Menu principal

| Touche       | Action                     |
|--------------|----------------------------|
| ↑ / ↓        | Choisir une option         |
| Entrée       | Valider                    |
| Échap        | Quitter le jeu             |

### Sélection des niveaux

| Touche          | Action                  |
|-----------------|-------------------------|
| ← → ↑ ↓         | Choisir un niveau       |
| Entrée          | Lancer le niveau        |
| Échap           | Retour au menu          |

### En jeu

| Touche       | Action                          |
|--------------|---------------------------------|
| ← → ↑ ↓      | Se déplacer / pousser une caisse |
| R            | Recommencer le niveau           |
| Échap ou Q   | Revenir au menu                 |

### Écrans de victoire

| Touche            | Action                                   |
|-------------------|------------------------------------------|
| Entrée ou Espace  | Niveau suivant / retour au menu (fin)    |

---

## Règles

- Le joueur avance d'une case à la fois, dans les quatre directions.
- Les murs bloquent le joueur et les caisses.
- Une caisse ne peut être poussée que si la case derrière elle est libre (sol ou cible).
- Chaque déplacement réussi compte comme un coup ; un déplacement bloqué ne compte pas.
- Un niveau est gagné quand toutes les caisses sont sur une cible.
- Une caisse posée sur une cible change de couleur (passe en tons bleu/vert).

---

## Structure du projet

```
PyxelPush/
├── levels/
│   ├── 00-Tutorial.txt
│   ├── 01-The-Cube.txt
│   └── ...
├── src/
│   ├── main.py (menu, jeu, victoire)
│   ├── constants.py (Tailles, FPS frequence de rafraîchissement par secondes, palette de couleurs)
│   ├── game/
│   │   └── game.py (Logique d'une partie : grille, joueur, poussée, victoire)
│   ├── lib/
│   │   ├── levels.py (Découverte, lecture et validation des niveaux)
│   │   ├── leaderboard.py (Sauvegarde des meilleurs scores (scores.json))
│   │   └── sprites.py (Sprites 16×16 dessinés en texte)
│   └── ui/
│       ├── renderer.py (Affichage de la grille et du joueur)
│       ├── hud.py (Bandeaux haut (niveau, coups) et bas (commandes))
│       ├── menu.py (Écran titre)
│       ├── level_select.py (Écran de choix du niveau)
│       └── screens.py (Message de victoire et écran de fin)
└── scores.json (Créé automatiquement (ignoré par Git))
```

La logique du jeu (`game/`, `lib/`) est séparée de l'affichage (`ui/`).
`main.py` ne fait qu'aiguiller entre les différents états : `menu`, `choix_niveau`, `jeu`, `gagne`, `victoire`.

---

## Représentation interne des niveaux

Les niveaux sont stockés dans des fichiers `.txt` du dossier `levels/`, au format standard Sokoban :

| Caractère | Signification     |
|-----------|-------------------|
| `#`       | Mur               |
| ` `       | Sol               |
| `.`       | Cible             |
| `$`       | Caisse            |
| `*`       | Caisse sur cible  |
| `@`       | Joueur            |
| `+`       | Joueur sur cible  |

**Chargement.** `LevelManager` liste les fichiers `levels/*.txt` et les trie par nom :
le préfixe numérique (`00-`, `01-`…) donne l'ordre, la suite du nom donne le titre affiché
(`02-The-House.txt` → « The House »). Ajouter un niveau = ajouter un fichier, sans toucher au code.

**Grille.** Chaque fichier est transformé en **liste de listes de caractères** (`grid[y][x]`).
On a gardé les mêmes caractères que dans le fichier plutôt que d'inventer d'autres codes :
la grille reste lisible quand on l'affiche pour déboguer, et la correspondance avec le fichier est directe.
Les listes (et non des chaînes) permettent de modifier une case directement quand une caisse bouge.

**Joueur.** La position du joueur est retirée de la grille et stockée à part (`player_x`, `player_y`).
La grille ne contient donc que le décor et les caisses ; le joueur est dessiné par-dessus.
Cela évite de devoir réécrire deux cases à chaque déplacement.

**Caisses et cibles.** Quand une caisse arrive sur une cible, la case devient `*` ;
quand elle en repart, la case redevient `.`. La cible n'est donc jamais perdue.
La victoire se vérifie simplement : le niveau est gagné quand il ne reste plus aucun `$` dans la grille.

**Validation.** Au chargement, le jeu vérifie qu'il y a exactement un joueur
et autant de caisses que de cibles ; sinon il lève une erreur explicite.

---

## Leaderboard

Le meilleur nombre de coups de chaque niveau est enregistré dans `scores.json` à la racine du projet
(le fichier est créé à la première victoire et ignoré par Git). Un score n'est remplacé que s'il est battu.

---

Projet réalisé en trinôme :

- Laeticia ASLAN SANTUCCI
- Reniko LICUANAN
- Margaux SOLIA