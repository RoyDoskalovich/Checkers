from typing import List

from checkers import ruleset
from checkers.board import Board, in_bounds, is_dark, clone
from checkers.moves import Move, Step


def simple_moves_from(board: Board, row: int, col: int, player: str) -> List[Move]:
    moves: List[Move] = []

    if board[row][col] != player:
        return moves

    row_dir = ruleset.WHITE_FORWARD_DIR if player == ruleset.WHITE else ruleset.BLACK_FORWARD_DIR

    for col_dir in (-1, +1):
        new_row, new_col = row + row_dir, col + col_dir
        if in_bounds(new_row, new_col) and is_dark(new_row, new_col) and board[new_row][new_col] is None:
            moves.append(
                Move(
                    path=(Step(row, col), Step(new_row, new_col)),
                    captures=()
                )
            )

    return moves


def capture_chains_from(board: Board, row: int, col: int, player: str) -> List[Move]:
    moves: List[Move] = []

    if board[row][col] != player:
        return moves

    row_dir = ruleset.WHITE_FORWARD_DIR if player == ruleset.WHITE else ruleset.BLACK_FORWARD_DIR
    enemy = ruleset.BLACK if player == ruleset.WHITE else ruleset.WHITE

    def dfs(cur_board: Board, cur_row: int, cur_col: int, path: list[Step], captures: list[Step]) -> None:
        extended = False

        for col_dir in (-1, +1):
            middle_row, middle_col = cur_row + row_dir, cur_col + col_dir
            landing_row, landing_col = cur_row + 2 * row_dir, cur_col + 2 * col_dir

            if not (in_bounds(middle_row, middle_col) and in_bounds(landing_row, landing_col)):
                continue
            if not is_dark(landing_row, landing_col):
                continue
            if cur_board[middle_row][middle_col] != enemy:
                continue
            if cur_board[landing_row][landing_col] is not None:
                continue

            new_board = clone(cur_board)
            new_board[cur_row][cur_col] = None
            new_board[middle_row][middle_col] = None
            new_board[landing_row][landing_col] = player

            new_path = path + [Step(landing_row, landing_col)]
            new_captures = captures + [Step(middle_row, middle_col)]
            extended = True

            if ruleset.ALLOW_MULTI_JUMP:
                dfs(new_board, landing_row, landing_col, new_path, new_captures)
            else:
                moves.append(Move(path=tuple(new_path), captures=tuple(new_captures)))

        if not extended and captures:
            moves.append(Move(path=tuple(path), captures=tuple(captures)))

    dfs(board, row, col, [Step(row, col)], [])
    return moves


def legal_moves(board: Board, player: str) -> List[Move]:
    captures: List[Move] = []
    steps: List[Move] = []

    for row in range(ruleset.BOARD_SIZE):
        for col in range(ruleset.BOARD_SIZE):
            if not is_dark(row, col):
                continue
            if board[row][col] != player:
                continue

            chains = capture_chains_from(board, row, col, player)
            if chains:
                captures += chains

    if captures and ruleset.MUST_CAPTURE:
        return deduplicate(captures)

    for row in range(ruleset.BOARD_SIZE):
        for col in range(ruleset.BOARD_SIZE):
            if not is_dark(row, col):
                continue
            if board[row][col] != player:
                continue

            simple_moves = simple_moves_from(board, row, col, player)
            if simple_moves:
                steps += simple_moves

    result = captures + steps
    return deduplicate(result)


def deduplicate(moves: List[Move]) -> List[Move]:
    seen = set()
    result: list[Move] = []

    for move in moves:
        key = (move.path, move.captures)
        if key not in seen:
            seen.add(key)
            result.append(move)

    return result
