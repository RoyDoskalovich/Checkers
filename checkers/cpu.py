from random import choice
from typing import Optional

from checkers import ruleset
from checkers.board import Board, clone, in_bounds, is_dark
from checkers.moves import Move
from checkers.generator import legal_moves


def choose_move(board: Board) -> Optional[Move]:
    optional_moves = legal_moves(board, ruleset.BLACK)
    if not optional_moves:
        return None

    max_captures = max((len(move.captures) for move in optional_moves), default=0)
    best_moves = [move for move in optional_moves if len(move.captures) == max_captures]
    safe_best = [move for move in best_moves if is_safe(board, move)]

    if safe_best:
        return choice(safe_best)
    if best_moves:
        return choice(best_moves)

    return choice(optional_moves)


def is_safe(board: Board, move: Move) -> bool:
    new_board = clone(board)
    start, end = move.path[0], move.path[-1]

    new_board[start.row][start.col] = None
    for capture in move.captures:
        new_board[capture.row][capture.col] = None
    new_board[end.row][end.col] = ruleset.BLACK

    for col_dir in (-1, +1):
        white_cur_row, white_cur_col = end.row - ruleset.WHITE_FORWARD_DIR, end.col + col_dir
        white_landing_row, white_landing_col = end.row + ruleset.WHITE_FORWARD_DIR, end.col - col_dir

        if not (in_bounds(white_cur_row, white_cur_col) and in_bounds(white_landing_row, white_landing_col)):
            continue
        if not is_dark(white_landing_row, white_landing_col):
            continue
        if (new_board[white_cur_row][white_cur_col] == ruleset.WHITE
                and new_board[white_landing_row][white_landing_col] is None):
            return False

    return True
