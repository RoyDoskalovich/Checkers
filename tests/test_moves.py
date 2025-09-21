import pytest
from checkers.moves import parse_input_move, Step, Move


def test_parse_variants_single_step():
    for txt in ("A3,B4", "A3-B4", "A3 B4", "a3,b4"):
        steps = parse_input_move(txt)
        assert [(step.row, step.col) for step in steps] == [(2, 0), (3, 1)]  # A3 -> B4.


def test_parse_multi_capture_chain():
    steps = parse_input_move("A3,C5,E7")
    assert [(step.row, step.col) for step in steps] == [(2, 0), (4, 2), (6, 4)]


def test_parse_errors():
    with pytest.raises(ValueError):
        parse_input_move("")
    with pytest.raises(ValueError):
        parse_input_move("A3")
    with pytest.raises(ValueError):
        parse_input_move("Z9")


def test_move_str_uses_labels_and_captures():
    path = (Step(2, 0), Step(4, 2), Step(6, 4))  # A3 -> C5 -> E7.
    caps = (Step(3, 1), Step(5, 3))  # B4, D6.
    move = Move(path=path, captures=caps)
    s = str(move)
    assert "A3 -> C5 -> E7" in s and "(captures: B4,D6)" in s
