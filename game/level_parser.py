from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

Pos = tuple[int, int]

FLOOR_CHARS = {" ", "-", "_"}
VALID_CHARS = {"#", ".", "$", "*", "@", "+"} | FLOOR_CHARS


class LevelError(ValueError):
    """Invalid level."""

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
    """Turn a level written as text into a State."""
    lines = [line.rstrip("\r\n") for line in text.splitlines()]
    lines = [line for line in lines if line.strip()]
    if not lines:
        raise LevelError("empty level")

    walls, goals, boxes = set(), set(), set()
    players: list[Pos] = []

    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            p = (r, c)
            if ch not in VALID_CHARS:
                raise LevelError(f"unknown character {ch!r} at line {r + 1}, column {c + 1}")
            if ch == "#":
                walls.add(p)
            elif ch == ".":
                goals.add(p)
            elif ch == "$":
                boxes.add(p)
            elif ch == "*":
                boxes.add(p)
                goals.add(p)
            elif ch == "@":
                players.append(p)
            elif ch == "+":
                players.append(p)
                goals.add(p)

    if len(players) != 1:
        raise LevelError(f"exactly 1 player required, found {len(players)}")
    if len(boxes) != len(goals):
        raise LevelError(f"{len(boxes)} box(es) for {len(goals)} goal(s)")

    return State(
        width=max(len(line) for line in lines),
        height=len(lines),
        walls=frozenset(walls),
        goals=frozenset(goals),
        boxes=frozenset(boxes),
        player=players[0],
        title=title,
    )


def load_levels(directory: Path) -> list[State]:
    
    files = sorted(directory.glob("level*.txt"), key=lambda f: int(f.stem.removeprefix("level")))
    if not files:
        raise LevelError(f"no level*.txt file found in {directory}")
    return [parse_level(f.read_text(encoding="utf-8"), title=f.stem) for f in files]

