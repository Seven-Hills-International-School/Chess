# Chess CLI — legal moves

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\cli\using-python-chess"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. Install these exact library versions if missing (once per environment):

```bat
python -m pip install python-chess==1.999 chess==1.11.2
```

4. Run:

```bat
python main.py
```

Try `e2e4`, `e7e5`, `g1f3`. Try an illegal move, then type `quit`. For promotion, enter five characters, for example `e7e8q`.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

The program plays a local two-human game. The chess library represents the board, validates moves, changes turns, detects checkmate and reports results. It does not contain a computer opponent.

## 3. Code walkthrough

### Initialise

```python
import chess

board = chess.Board()
```

**Line by line** (numbering refers to the snippet above):

1. Imports the chess library installed by python-chess.
2. Blank separator.
3. Creates a board containing the standard starting position.

### Play

```python
while not board.is_game_over():
    print(board)
    print("White to move" if board.turn else "Black to move")
    move = input("Move (e2e4) or quit: ")

    if move == "quit":
        break

    try:
        board.push_uci(move)
    except ValueError:
        print("Illegal move. Try again.")
```

**Line by line** (numbering refers to the snippet above):

1. Continues while the position is not game-over. not reverses the Boolean result.
2. Displays the current position.
3. Prints White if board.turn is True, otherwise Black.
4. Reads the player's UCI move as a string.
5. Blank separator.
6. Checks for the quit command.
7. Stops the loop.
8. Blank separator.
9. Starts a block that might raise an exception.
10. Asks the library to parse, validate and apply the move.
11. Catches invalid or illegal move errors instead of crashing.
12. Tells the player to try again.

### Display the result

```python
print(board)
print("Result:", board.result())
```

**Line by line** (numbering refers to the snippet above):

1. Prints the final position, even if the player quit early.
2. Prints 1-0, 0-1 or 1/2-1/2 for a completed game; * means unfinished.

## 4. Experiments

Print `board.legal_moves.count()` or `list(board.legal_moves)` before reading a move. Try Scholar's Mate: e2e4 e7e5 d1h5 b8c6 f1c4 g8f6 h5f7.
