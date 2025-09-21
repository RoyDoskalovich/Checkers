from typing import Literal

from checkers import ruleset
from checkers.board import Board
from checkers.moves import Move
from checkers.generator import legal_moves

Result = Literal["ongoing", "white", "black"]


def apply_move(board: Board, move: Move) -> None:
    start, end = move.path[0], move.path[-1]

    piece = board[start.row][start.col]
    if piece not in (ruleset.BLACK, ruleset.WHITE):
        raise ValueError(f"No piece to move at {start}.")

    board[start.row][start.col] = None
    for capture in move.captures:
        board[capture.row][capture.col] = None
    board[end.row][end.col] = piece


def has_reached_the_end_of_the_board(board: Board, player: str) -> bool:
    target_row_index = (ruleset.BOARD_SIZE - 1) if player == ruleset.WHITE else 0
    target_row = board[target_row_index]
    return any(cell == player for cell in target_row)


def has_any_moves(board: Board, player: str) -> bool:
    return len(legal_moves(board, player)) > 0


def game_result(board: Board) -> Literal["ongoing", "white", "black", "draw"]:
    if ruleset.WIN_ON_REACH_TO_END:
        if has_reached_the_end_of_the_board(board, ruleset.WHITE):
            return "white"
        elif has_reached_the_end_of_the_board(board, ruleset.BLACK):
            return "black"
    return "ongoing"
