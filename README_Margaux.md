Représentation interne des niveaux

Les niveaux sont écrits dans des fichiers texte (`levels/level1.txt`, …jusqu'au niveau 4) au format standard Sokoban
(`#` mur, espace sol, `.` cible, `$` caisse, `*` caisse sur cible, `@` joueur, `+` joueur sur cible).

Au lancement de chaque niveau, la fonction `charger_niveau(chemin)` (`game/levels.py`) lit le fichier
et le transforme en un dictionnaire `state` :

| Clé      | Type                 | Contenu                                                 |
| -------- | -------------------- | ------------------------------------------------------- |
| `grid`   | liste de listes      | le décor fixe : `grid[y][x]` vaut `'#'`, `'.'` ou `' '` |
| `player` | tuple `(x, y)`       | la position du joueur                                   |
| `boxes`  | ensemble de `(x, y)` | les positions des caisses                               |
| `moves`  | entier               | le nombre de coups joués                                |

**Pourquoi ce choix ?** On sépare le décor, qui ne bouge jamais, des éléments mobiles (joueur et caisses) :

- un déplacement ne modifie que `player` et `boxes`, la grille n'est jamais réécrite ;
- une cible reste une cible même quand une caisse ou le joueur est dessus, comme le demande le sujet ;
- un ensemble (`set`) permet de tester très simplement s'il y a une caisse sur une case : `(x, y) in boxes` ;
- la victoire se vérifie en comparant les positions des caisses à celles des cibles ;
- recommencer un niveau revient à relire son fichier : on obtient un état neuf, avec le compteur à 0.

Au chargement, le niveau est vérifié (un seul joueur, autant de caisses que de cibles, aucun caractère
inconnu) ; sinon une erreur claire indique le fichier et le problème.

## Leaderboard

Le meilleur nombre de coups de chaque niveau est enregistré dans `scores.json` (`game/leaderboard.py`).
Ce fichier est créé automatiquement et n'est pas versionné (`.gitignore`).

## Lancer les tests

Depuis le dossier `PyxelPush/` :

```
python -m unittest tests.test_levels
```
