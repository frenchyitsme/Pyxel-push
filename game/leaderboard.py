import json
import os

from game.levels import PROJECT_DIR

SCORES_FILE = os.path.join(PROJECT_DIR, "scores.json")


def load_scores():
    
    if not os.path.exists(SCORES_FILE):
        return {}
    try:
        with open(SCORES_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        
        return {}


def save_scores(scores):
    
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2)


def best_scorses(level_number):
    
    return load_scores().get(str(level_number))


def record_scores(level_number, moves):
    
    scores = load_scores()
    key = str(level_number)
    if key not in scores or moves < scores[key]:
        scores[key] = moves
        save_scores(scores)
        return True
    return False