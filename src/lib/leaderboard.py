
import json
import os
from pathlib import Path


class LeaderBoard:
    """Gestion des meilleurs scores de chaque niveau."""

    def __init__(self):
        # Fichier scores.json à la racine du projet
        self.scores_file = (
            Path(__file__).resolve().parent.parent.parent / "scores.json"
        )

        self.scores = self.load_scores()

    def load_scores(self):
        """Charge les scores depuis le fichier JSON."""

        if not self.scores_file.exists():
            return {}

        try:
            with open(self.scores_file, "r", encoding="utf-8") as file:
                scores = json.load(file)

                if isinstance(scores, dict):
                    return scores

                return {}

        except (json.JSONDecodeError, OSError):
            return {}

    def save_scores(self):
        """Sauvegarde les scores dans le fichier JSON."""

        self.scores_file.parent.mkdir(parents=True, exist_ok=True)

        with open(self.scores_file, "w", encoding="utf-8") as file:
            json.dump(self.scores, file, indent=4)

    def best_score(self, level_number):
        """Renvoie le meilleur score d'un niveau."""

        return self.scores.get(str(level_number))

    def record_score(self, level_number, moves):
        """
        Enregistre un score si celui-ci améliore le record.

        Renvoie True si un nouveau record est réalisé,
        False sinon.
        """

        key = str(level_number)

        if moves < 0:
            return False

        previous_score = self.best_score(level_number)

        if previous_score is None or moves < previous_score:
            self.scores[key] = moves
            self.save_scores()
            return True

        return False

    def reset_scores(self):
        """Supprime tous les records."""

        self.scores = {}
        self.save_scores()

    def get_all_scores(self):
        """Renvoie tous les scores enregistrés."""

        return self.scores
