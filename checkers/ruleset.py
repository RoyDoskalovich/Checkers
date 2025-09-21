BOARD_SIZE: int = 8
COLS: str = "ABCDEFGH"

WHITE: str = "w"
BLACK: str = "b"

WHITE_FORWARD_DIR: int = +1
BLACK_FORWARD_DIR: int = -1

START_ROWS_WHITE: tuple[int, ...] = (0, 1, 2)
START_ROWS_BLACK: tuple[int, ...] = (5, 6, 7)

FORWARD_ONLY_MOVE: bool = True
FORWARD_ONLY_CAPTURES: bool = True
MUST_CAPTURE: bool = False
ALLOW_MULTI_JUMP: bool = True

WIN_ON_REACH_TO_END: bool = True
WIN_ON_OPPONENT_NO_MOVES: bool = True

MOVE_TOKEN_PATTERN: str = r"^([A-Ha-h])([1-8])$"
SINGLE_STEP_SEPARATORS: tuple[str, ...] = ("-", " ")
CHAIN_SEPARATOR: str = ","

SHOW_LIGHT_SQUARE: str = "·"
SHOW_EMPTY_DARK: str = "_"
PIECE_CHAR_WHITE: str = WHITE
PIECE_CHAR_BLACK: str = BLACK
