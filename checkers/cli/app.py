from typing import Optional

from checkers import ruleset
from checkers.board import Board, new_board, to_ascii
from checkers.moves import Step, Move, parse_input_move
from checkers.generator import legal_moves
from checkers.engine import apply_move, has_any_moves, has_reached_the_end_of_the_board
from checkers.cpu import choose_move
from checkers.cli import messages


def prompt_human_move(board: Board) -> Optional[Move]:
    raw = input(messages.PROMPT).strip()

    if raw.lower() in {"q", "quit", "exit"}:
        return None

    try:
        steps = parse_input_move(raw)
    except ValueError:
        print(messages.INVALID_INPUT)
        return prompt_human_move(board)

    path_tuple = tuple(steps)
    legal = legal_moves(board, ruleset.WHITE)
    for move in legal:
        if move.path == path_tuple:
            return move

    if not legal:
        print(messages.NO_LEGAL_MOVES)
    else:
        print(messages.ILLEGAL_MOVE)
        print(messages.SOME_LEGAL_MOVES_HEADER)
        for move in legal[:5]:
            print(f" - {move}")
        if len(legal) > 5:
            print(messages.MORE_MOVES.format(n=len(legal) - 5))
        print()
    return prompt_human_move(board)


def play_game() -> None:
    board = new_board()
    print(messages.TITLE)
    print(messages.ROLE_LINE)

    while True:
        print(to_ascii(board))

        if has_reached_the_end_of_the_board(board, ruleset.WHITE):
            print(messages.WIN_WHITE_FAR)
            break

        if not has_any_moves(board, ruleset.WHITE):
            print(messages.LOSE_WHITE_STUCK)
            break
        human_move = prompt_human_move(board)
        if human_move is None:
            print(messages.GOODBYE)
            break

        apply_move(board, human_move)
        print(messages.YOU_PLAYED.format(move=human_move))

        black_moves = legal_moves(board, ruleset.BLACK)
        if not black_moves:
            print(to_ascii(board))
            print(messages.WIN_BLACK_STUCK)
            break

        computer_move = choose_move(board)
        if computer_move is None:
            print(messages.WHITE_WIN_BY_DEFAULT)
            break

        apply_move(board, computer_move)
        print(messages.CPU_PLAYED.format(move=computer_move))

        if has_reached_the_end_of_the_board(board, ruleset.BLACK):
            print(to_ascii(board))
            print(messages.LOSE_BLACK_FAR)
            break

        if not has_any_moves(board, ruleset.WHITE):
            print(to_ascii(board))
            print(messages.LOSE_WHITE_STUCK)
            break

    print(messages.THANKS)


if __name__ == "__main__":
    play_game()
