from checkers import ruleset
from checkers.board import Board
from checkers.moves import Move, Step
from checkers.engine import apply_move, has_reached_the_end_of_the_board, has_any_moves
from checkers.generator import legal_moves
from checkers.cpu import choose_move, is_safe
from tests.conftest import empty_board, place


def test_apply_move_removes_captured_and_lands_correctly(empty_board: Board):
    board = empty_board
    # White jumps from B3 (2,1) over C4 (3,2) to D5 (4,3).
    place(board, 2, 1, ruleset.WHITE)
    place(board, 3, 2, ruleset.BLACK)
    move = Move(path=(Step(2, 1), Step(4, 3)), captures=(Step(3, 2),))
    apply_move(board, move)

    assert board[2][1] is None
    assert board[3][2] is None
    assert board[4][3] == ruleset.WHITE


def test_has_reached_end_of_board_detects_win(empty_board: Board):
    board = empty_board
    place(board, 7, 2, ruleset.WHITE)
    assert has_reached_the_end_of_the_board(board, ruleset.WHITE)


def test_cpu_prefers_max_captures_and_safe(empty_board: Board, monkeypatch):
    board = empty_board
    # Construct a position where BLACK has two legal moves:
    # - one simple step (no capture)
    # - one capture (preferred)
    place(board, 5, 4, ruleset.BLACK)
    place(board, 4, 3, ruleset.WHITE)

    moves = legal_moves(board, ruleset.BLACK)
    assert any(len(move.captures) > 0 for move in moves)

    chosen = choose_move(board)
    assert chosen is not None

    max_captures = max(len(move.captures) for move in moves)
    assert len(chosen.captures) == max_captures


def test_is_safe_flags_immediate_white_reply_capture(empty_board: Board):
    board = empty_board
    # After BLACK moves to E6 (5,4), can WHITE immediately capture from D5 (4,3) to F7 (6,5)?
    # Setup: WHITE at D5 (4,3), landing F7 (6,5) must be empty, our BLACK landing at E6 (5,4)
    # I'll test a BLACK simple move from D7 (6,3) to E6 (5,4) and see it's unsafe.
    place(board, 6, 3, ruleset.BLACK)
    place(board, 4, 3, ruleset.WHITE)

    # Candidate BLACK move: D7 -> E6
    move = Move(path=(Step(6, 3), Step(5, 4)), captures=())

    # WHITE could capture E6 by coming from D5 to F7 if F7 empty:
    assert not is_safe(board, move)
