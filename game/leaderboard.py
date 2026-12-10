"""Leaderboard : il sauvegarde le plus petit nombre de coups réalisé pour chaque niveau.

Les scores sont stockés dans score.JSON est à la racine du projet, sous la forme :
    {"1": 12, "2": 30}
(clé = numéro du niveau, valeur = meilleur nombre de coups)
"""

import json
import os

from game.levels import PROJECT_DIR

SCORES_FILE = os.path.join(PROJECT_DIR, "scores.json")


def charger_scores():
    """Renvoie le dictionnaire des meilleurs scores ({} si aucun score)."""
    if not os.path.exists(SCORES_FILE):
        return {}
    try:
        with open(SCORES_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        # Fichier abîmé ou illisible : on repart de zéro plutôt que de planter
        return {}


def sauvegarder_scores(scores):
    """Écrit le dictionnaire des scores dans le fichier."""
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2)


def meilleur_score(numero_niveau):
    """Renvoi le meilleur nombre de coups du niveau, ou None s'il n'a jamais été réussi."""
    return charger_scores().get(str(numero_niveau))


def enregistrer_score(numero_niveau, coups):
    """Sauvegarde le score si il bats le record. Renvoie True si c'est un nouveau record."""
    scores = charger_scores()
    cle = str(numero_niveau)
    if cle not in scores or coups < scores[cle]:
        scores[cle] = coups
        sauvegarder_scores(scores)
        return True
    return False