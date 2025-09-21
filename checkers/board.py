from typing import Optional

from checkers import ruleset

Piece = str
Board = list[list[Optional[Piece]]]

COL_TO_IDX = {c: i for i, c in enumerate(ruleset.COLS)}
IDX_TO_COL = {i: c for i, c in enumerate(ruleset.COLS)}


def in_bounds(row: int, col: int) -> bool:
    return 0 <= row < ruleset.BOARD_SIZE and 0 <= col < ruleset.BOARD_SIZE


def is_dark(row: int, col: int) -> bool:
    return (row + col) % 2 == 1


def square_label(row: int, col: int) -> str:
    assert in_bounds(row, col), f"Out of bounds: ({row},{col})"
    return f"{IDX_TO_COL[col]}{row + 1}"


def parse_label(label: str) -> tuple[int, int]:
    if not label or len(label) < 2:
        raise ValueError("Label must be like 'A3'.")

    col_char, row_part = label[0].upper(), label[1]

    if col_char not in COL_TO_IDX:
        raise ValueError(f"Column must be A..{ruleset.COLS[-1]} (got '{col_char}').")

    if not row_part.isdigit():
        raise ValueError(f"Row must be a digit 1..{ruleset.BOARD_SIZE} (got '{row_part}').")

    row_num = int(row_part)
    if not (1 <= row_num <= ruleset.BOARD_SIZE):
        raise ValueError(f"Row out of range 1..{ruleset.BOARD_SIZE} (got {row_num}).")

    col = COL_TO_IDX[col_char]
    row = row_num - 1

    if not in_bounds(row, col):
        raise ValueError(f"Coordinates out of bounds: ({row},{col}).")

    return row, col


def new_board() -> Board:
    board: Board = [[None for _ in range(ruleset.BOARD_SIZE)] for _ in range(ruleset.BOARD_SIZE)]

    # White:
    for row in ruleset.START_ROWS_WHITE:
        for col in range(ruleset.BOARD_SIZE):
            if is_dark(row, col):
                board[row][col] = ruleset.WHITE

        # Black:
    for row in ruleset.START_ROWS_BLACK:
        for col in range(ruleset.BOARD_SIZE):
            if is_dark(row, col):
                board[row][col] = ruleset.BLACK

    return board


def clone(board: Board) -> Board:
    return [row[:] for row in board]


def to_ascii(board: Board) -> str:
    lines = []
    header = "   " + " ".join(ruleset.COLS)
    lines.append(header)

    for row in range(ruleset.BOARD_SIZE - 1, -1, -1):
        row_str = f"{row + 1} |"
        for col in range(ruleset.BOARD_SIZE):
            if not is_dark(row, col):
                row_str += f"{ruleset.SHOW_LIGHT_SQUARE} "
            else:
                piece = board[row][col]
                if piece is None:
                    row_str += f"{ruleset.SHOW_EMPTY_DARK} "
                elif piece == ruleset.WHITE:
                    row_str += f"{ruleset.PIECE_CHAR_WHITE} "
                else:
                    row_str += f"{ruleset.PIECE_CHAR_BLACK} "

        row_str += f"| {row + 1}"
        lines.append(row_str)

    lines.append(header)
    return "\n".join(lines)


if __name__ == "__main__":
    board = new_board()
    print(to_ascii(board))
