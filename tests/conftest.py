import pytest
from checkers import ruleset
from checkers.board import Board, in_bounds, is_dark


@pytest.fixture
def empty_board() -> Board:
    return [[None for _ in range(ruleset.BOARD_SIZE)] for _ in range(ruleset.BOARD_SIZE)]


def place(board: Board, row: int, col: int, piece: str) -> None:
    assert in_bounds(row, col) and is_dark(row, col), f"Bad square ({row},{col})"
    board[row][col] = piece
