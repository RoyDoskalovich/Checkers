from checkers import ruleset
from checkers.board import new_board, parse_label, square_label, is_dark, in_bounds, to_ascii


def test_square_label_and_parse_roundtrip():
    row, col = parse_label("A1")
    assert (row, col) == (0, 0)
    assert square_label(row, col) == "A1"

    row, col = parse_label("H8")
    assert (row, col) == (7, 7)
    assert square_label(row, col) == "H8"


def test_in_bounds_and_dark_squares():
    assert in_bounds(0, 0)
    assert not in_bounds(-1, 0)
    assert not in_bounds(0, 8)

    assert is_dark(0, 1) and not is_dark(0, 0)


def test_new_board_layout_and_ascii_header():
    board = new_board()

    white = sum(cell == ruleset.WHITE for row in board for cell in row)
    black = sum(cell == ruleset.BLACK for row in board for cell in row)
    assert white == 12 and black == 12

    ascii_view = to_ascii(board)
    assert "A B C D E F G H" in ascii_view
    assert "\n8 |" in ascii_view and "| 1\n" in ascii_view
