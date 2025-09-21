from checkers import ruleset
from checkers.generator import simple_moves_from, capture_chains_from, legal_moves

from tests.conftest import empty_board, place


def test_simple_moves_from_two_diagonals(empty_board):
    board = empty_board
    # Place a white man at (2,1) = B3 (dark), forward dir +1.
    place(board, 2, 1, ruleset.WHITE)
    moves = simple_moves_from(board, 2, 1, ruleset.WHITE)
    ends = [move.path[-1] for move in moves]
    assert sorted((end.row, end.col) for end in ends) == [(3, 0), (3, 2)]


def test_single_capture_chain(empty_board):
    board = empty_board
    # White at B3 (2,1), Black at C4 (3,2), landing D5 (4,3) empty.
    place(board, 2, 1, ruleset.WHITE)
    place(board, 3, 2, ruleset.BLACK)
    chains = capture_chains_from(board, 2, 1, ruleset.WHITE)
    assert len(chains) == 1
    move = chains[0]
    assert [(step.row, step.col) for step in move.path] == [(2, 1), (4, 3)]
    assert [(step.row, step.col) for step in move.captures] == [(3, 2)]


def test_multi_jump_chain_white(empty_board):
    board = empty_board
    # A3->C5->E7 style: white at B3 (2,1), blacks at C4 (3,2) and E6 (5,4), landings D5 (4,3), F7 (6,5).
    place(board, 2, 1, ruleset.WHITE)
    place(board, 3, 2, ruleset.BLACK)
    place(board, 5, 4, ruleset.BLACK)
    chains = capture_chains_from(board, 2, 1, ruleset.WHITE)
    assert len(chains) == 1
    move = chains[0]
    assert [(step.row, step.col) for step in move.path] == [(2, 1), (4, 3), (6, 5)]
    assert [(step.row, step.col) for step in move.captures] == [(3, 2), (5, 4)]


def test_legal_moves_must_capture_toggle(empty_board, monkeypatch):
    board = empty_board
    # White has one capture and also simple steps - when MUST_CAPTURE=True, only capture should be returned.
    place(board, 2, 1, ruleset.WHITE)
    place(board, 3, 2, ruleset.BLACK)
    # landing at A4 (3,0) is empty by default.

    # MUST_CAPTURE = True:
    monkeypatch.setattr(ruleset, "MUST_CAPTURE", True, raising=False)
    captures_only = legal_moves(board, ruleset.WHITE)
    assert all(len(move.captures) > 0 for move in captures_only)

    # MUST_CAPTURE = False:
    monkeypatch.setattr(ruleset, "MUST_CAPTURE", False, raising=False)
    mixed = legal_moves(board, ruleset.WHITE)
    assert any(len(move.captures) > 0 for move in mixed) and any(len(move.captures) == 0 for move in mixed)
