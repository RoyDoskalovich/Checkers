import re
from dataclasses import dataclass
from typing import Tuple

from checkers.board import square_label, parse_label
from checkers import ruleset


@dataclass(frozen=True)
class Step:
    row: int
    col: int

    def __str__(self) -> str:
        return square_label(self.row, self.col)


@dataclass(frozen=True)
class Move:
    path: Tuple[Step, ...]
    captures: Tuple[Step, ...] = ()

    def __str__(self) -> str:
        path_labels = " -> ".join(square_label(step.row, step.col) for step in self.path)

        if self.captures:
            captures = ",".join(str(step) for step in self.captures)
            return f"{path_labels} (captures: {captures})"

        return path_labels


def parse_input_move(input_move: str) -> list[Step]:
    if not input_move or not input_move.strip():
        raise ValueError("Empty move input.")

    tokens = re.split(r"[,\-\s]+", input_move.strip())
    tokens = [t for t in tokens if t]

    if len(tokens) < 2:
        raise ValueError("A move must contain at least two squares, e.g., 'A3,B4'.")

    steps: list[Step] = []

    for token in tokens:
        if not re.match(ruleset.MOVE_TOKEN_PATTERN, token):
            raise ValueError(f"Bad square '{token}': must look like A3..H8.")

        row, col = parse_label(token)
        steps.append(Step(row, col))

    return steps


if __name__ == "__main__":
    demo = "a4,c2"
    try:
        s = parse_input_move(demo)
        print("Parsed steps:", [str(x) for x in s])
        m = Move(tuple(s))
        print("Move:", m)
    except ValueError as e:
        print("Error:", e)
