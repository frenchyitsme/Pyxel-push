"""Leaderboard : il sauvegarde le plus petit nombre de coups réalisé pour chaque niveau.

Les scores sont stockés dans score.JSON est à la racine du projet, sous la forme :
    {"1": 12, "2": 30}
(clé = numéro du niveau, valeur = meilleur nombre de coups)
"""

import json
import os

from game.levels import PROJECT_DIR

SCORES_FILE = os.path.join(PROJECT_DIR, "scores.json")


def load_scores():
    """Renvoie le dictionnaire des meilleurs scores ({} si aucun score)."""
    if not os.path.exists(SCORES_FILE):
        return {}
    try:
        with open(SCORES_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        
        return {}


def save_scores(scores):
    """Écrit le dictionnaire des scores dans le fichier."""
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2)


def best_scorses(level_number):
    """Renvoi le meilleur nombre de coups du niveau, ou None s'il n'a jamais été réussi."""
    return load_scores().get(str(level_number))


def record_scores(level_number, moves):
    """Sauvegarde le score si il bats le record. Renvoie True si c'est un nouveau record."""
    scores = load_scores()
    key = str(level_number)
    if key not in scores or moves < scores[key]:
        scores[key] = moves
        save_scores(scores)
        return True
    return False