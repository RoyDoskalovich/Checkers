# Simple Checkers (Python)

A minimal implementation of a Checkers game where a **human plays as WHITE** and the **computer plays as BLACK**.  
This variant is simplified: pieces move and capture **forward only**, and the game ends when a player reaches the far
rank or when the opponent has no moves left.

---

## Project Structure

- **`checkers/board.py`** - board representation and helper functions (coordinates, ASCII display).
- **`checkers/moves.py`** - `Step` and `Move` dataclasses, plus parsing human input like `A3,B4`.
- **`checkers/generator.py`** - generates all legal moves: simple steps, captures, and capture chains.
- **`checkers/engine.py`** - applies moves to the board and checks win conditions.
- **`checkers/cpu.py`** - CPU logic for BLACK: prefers maximum captures, then safe moves, with random tie-breaks.
- **`checkers/ruleset.py`** - constants for board size, piece symbols, and rule toggles (`MUST_CAPTURE`, etc.).
- **`checkers/cli/app.py`** - command-line game loop: prints board, prompts user, lets CPU reply.
- **`checkers/cli/messages.py`** - user-facing text strings, kept separate from logic for clarity and easy updates.

Tests live in the `tests/` directory and cover all major modules.

---

## How to Play

1. Run the CLI app:
   ```bash
   python -m checkers.cli.app
   ```

2. You will see the board in ASCII:
   ```
       A B C D E F G H
   8 | b · b · b · b · | 8
   7 | · b · b · b · b | 7
   ...
   1 | · w · w · w · w | 1
       A B C D E F G H
   ```

3. Enter your moves as coordinates:
    - Examples: `A3,B4`, `A3-B4`, `A3 C5 E7`
    - Use commas, dashes, or spaces as separators.
    - Enter `q` to quit.

4. The computer will reply with its move.

---

## Rules

- Pieces move diagonally **forward only**.
- Captures are forward only.
- Multiple jumps in a single turn are allowed.
- Game ends if:
    - A player reaches the end of the board.
    - A player has no legal moves left.

---

## Running the Tests

Tests use [pytest](https://docs.pytest.org/).

1. Install pytest if not installed:
   ```bash
   pip install pytest
   ```

2. From the project root, run:
   ```bash
   pytest -q
   ```

This will discover and run all tests under the `tests/` folder.

---
