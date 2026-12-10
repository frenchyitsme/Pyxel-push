from pathlib import Path


LEVELS_DIR = Path(__file__).resolve().parent.parent.parent / "levels"


class LevelManager:

    def __init__(self):
        self.levels = self.discover_levels()

    def discover_levels(self):
        """Find all level files and sort them by filename."""
        files = sorted(LEVELS_DIR.glob("*.txt"))

        levels = []

        for file in files:
            level_id, name = file.stem.split("-", 1)

            levels.append({
                "id": level_id,
                "name": name.replace("-", " "),
                "path": file
            })

        return levels

    def load(self, index):
        #Load a level and return its grid anyoud player position
        level = self.levels[index]

        grid = [
            list(row)
            for row in level["path"].read_text(
                encoding="utf-8"
            ).splitlines()
        ]

        player_positions = []

        for y, row in enumerate(grid):
            for x, char in enumerate(row):
                if char == "@":
                    player_positions.append((x, y))

        if len(player_positions) != 1:
            raise ValueError(
                f"Level {level['id']} must contain exactly one player (@)"
            )
        # On compte les caisses et les cibles du niveau
        caisses = 0
        cibles = 0

        for row in grid:
            for char in row:
                if char == "$":      # caisse seule
                    caisses += 1
                elif char in (".", "+"):   # cible vide
                    cibles += 1
                elif char == "*":    # caisse déjà sur une cible
                    caisses += 1
                    cibles += 1

        if caisses != cibles:
            raise ValueError(
                f"Niveau {level['id']} : il y a {caisses} caisse(s) "
                f"et {cibles} cible(s), il en faut autant !"
            )
        
        player_x, player_y = player_positions[0]

        return grid, player_x, player_y

    def get_count(self):
        return len(self.levels)