

"""Lecture de niveaux Sokoban (.txt) et conversion en `State`.
 
Symboles :
    #  mur
    .  cible
    $  caisse
    *  caisse sur une cible
    @  joueur
    +  joueur sur une cible
    (espace, '-' ou '_')  sol vide
 
Un fichier peut contenir plusieurs niveaux séparés par des lignes vides.
Les lignes commençant par ';' sont des commentaires (la première sert de titre).
"""
 
from __future__ import annotations
 
from dataclasses import dataclass, field
from pathlib import Path
 
Pos = tuple[int, int]  # (ligne, colonne)
 
FLOOR_CHARS = {" ", "-", "_"}
VALID_CHARS = {"#", ".", "$", "*", "@", "+"} | FLOOR_CHARS
 
 
class LevelError(ValueError):
    """Niveau invalide."""
 
 
@dataclass(frozen=True)
class State:
    width: int
    height: int
    walls: frozenset[Pos]
    goals: frozenset[Pos]
    boxes: frozenset[Pos]
    player: Pos
    title: str = ""
 
    def is_solved(self) -> bool:
        return self.boxes == self.goals
 
    def to_text(self) -> str:
        """Reconvertit l'état en texte (aller-retour possible)."""
        rows = []
        for r in range(self.height):
            row = []
            for c in range(self.width):
                p = (r, c)
                if p in self.walls:
                    ch = "#"
                elif p == self.player:
                    ch = "+" if p in self.goals else "@"
                elif p in self.boxes:
                    ch = "*" if p in self.goals else "$"
                elif p in self.goals:
                    ch = "."
                else:
                    ch = " "
                row.append(ch)
            rows.append("".join(row).rstrip())
        return "\n".join(rows)
 
 
def parse_level(text: str, title: str = "") -> State:
    lines = [l.rstrip("\r\n") for l in text.splitlines()]
    lines = [l for l in lines if l.strip()]
    if not lines:
        raise LevelError("niveau vide")
 
    walls, goals, boxes = set(), set(), set()
    players: list[Pos] = []
 
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            p = (r, c)
            if ch not in VALID_CHARS:
                raise LevelError(f"caractère inconnu {ch!r} en ligne {r + 1}, colonne {c + 1}")
            if ch == "#":
                walls.add(p)
            elif ch == ".":
                goals.add(p)
            elif ch == "$":
                boxes.add(p)
            elif ch == "*":
                boxes.add(p); goals.add(p)
            elif ch == "@":
                players.append(p)
            elif ch == "+":
                players.append(p); goals.add(p)
 
    if len(players) != 1:
        raise LevelError(f"il faut exactement 1 joueur, trouvé {len(players)}")
    if len(boxes) != len(goals):
        raise LevelError(f"{len(boxes)} caisse(s) pour {len(goals)} cible(s)")
 
    return State(
        width=max(len(l) for l in lines),
        height=len(lines),
        walls=frozenset(walls),
        goals=frozenset(goals),
        boxes=frozenset(boxes),
        player=players[0],
        title=title,
    )
 
 
def parse_levels(text: str) -> list[State]:
    """Découpe un texte en plusieurs niveaux (séparés par lignes vides)."""
    levels, block, title = [], [], ""
 
    def flush():
        nonlocal block, title
        if block:
            levels.append(parse_level("\n".join(block), title))
        block, title = [], ""
 
    for raw in text.splitlines():
        line = raw.rstrip("\r\n")
        if line.lstrip().startswith(";"):
            if block:
                flush()
            if not title:
                title = line.lstrip()[1:].strip()
        elif line.strip() == "":
            flush()
        else:
            block.append(line)
    flush()
    return levels
 
 
def load_file(path: str | Path) -> list[State]:
    return parse_levels(Path(path).read_text(encoding="utf-8"))
 
 
def load_dir(directory: str | Path) -> dict[str, list[State]]:
    """Charge tous les .txt d'un dossier : {nom_fichier: [State, ...]}."""
    return {p.name: load_file(p) for p in sorted(Path(directory).glob("*.txt"))}
 
 
if __name__ == "__main__":
    import sys
 
    for arg in sys.argv[1:] or ["."]:
        p = Path(arg)
        files = {p.name: load_file(p)} if p.is_file() else load_dir(p)
        for name, states in files.items():
            for i, s in enumerate(states, 1):
                print(f"== {name} #{i} {s.title} ({s.width}x{s.height}, "
                      f"{len(s.boxes)} caisses, joueur {s.player})")
                print(s.to_text())