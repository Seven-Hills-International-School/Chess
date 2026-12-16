# Chess analyser — python-chess and Stockfish

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\analyser\using-library"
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

Press Enter for the initial position. Expected: Check False, Checkmate False, 20 legal moves, 39 material points each.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

### Run the optional Stockfish example

Stockfish is a separate executable, not the Python chess package. Download a suitable Windows binary from https://stockfishchess.org/download/, extract it, and note the full path to its executable. On this workstation Stockfish was not found on PATH during verification. The program can prompt for its path.

```bat
where stockfish
python stockfish_demo.py
```

If the first command cannot find it, enter the full executable path at the prompt. Press Enter for the starting position. Stockfish's exact version depends on the binary you install; the demo was not engine-tested.

## 2. Files and responsibilities

- `main.py`: legal moves, check, checkmate, material and captures.
- `stockfish_demo.py`: asks a real external chess engine for an evaluation and recommended move.

## 3. main.py walkthrough

### Read and inspect a position

```python
import chess

board = chess.Board()
fen = input("Enter FEN (or Enter for starting position): ")
if fen != "":
    board = chess.Board(fen)

print(board)
print("Check:", board.is_check())
print("Checkmate:", board.is_checkmate())
print("Legal moves:", board.legal_moves.count())
```

**Line by line** (numbering refers to the snippet above):

1. Imports the chess library.
2. Blank separator.
3. Creates the starting position.
4. Reads an optional full FEN.
5. Checks whether the user supplied one.
6. Creates a board from it; a malformed FEN can raise ValueError.
7. Blank separator.
8. Displays the board.
9. Checks if the side to move is in check.
10. Checks if the side to move is checkmated.
11. Counts legal moves for the side to move.

### Material

```python
values = {1: 1, 2: 3, 3: 3, 4: 5, 5: 9, 6: 0}
white = 0
black = 0

for piece in values:
    white = white + len(board.pieces(piece, chess.WHITE)) * values[piece]
    black = black + len(board.pieces(piece, chess.BLACK)) * values[piece]

print("White material:", white)
print("Black material:", black)
```

**Line by line** (numbering refers to the snippet above):

1. Maps python-chess piece type IDs (pawn, knight, bishop, rook, queen, king) to their material values.
2. Initialises White's total.
3. Initialises Black's total.
4. Blank separator.
5. Loops over each piece type.
6. Counts White pieces of that type, multiplies by value and adds to total.
7. Does the same for Black.
8. Blank separator.
9. Displays White's material.
10. Displays Black's material.

### Find captures

```python
print("Available captures:")
for move in board.legal_moves:
    if board.is_capture(move):
        print(move)
```

**Line by line** (numbering refers to the snippet above):

1. Prints the heading.
2. Iterates over legal moves only.
3. Checks whether the move captures a piece.
4. Prints the move in coordinate notation.

## 4. stockfish_demo.py walkthrough

### Locate the engine

```python
import chess
import chess.engine
import shutil

path = shutil.which("stockfish")
if path is None:
    path = input("Path to stockfish.exe: ").strip('"')
```

**Line by line** (numbering refers to the snippet above):

1. Imports board and move tools.
2. Imports the interface for communicating with an external chess engine.
3. Imports standard Python utilities for finding executables.
4. Blank separator.
5. Looks for Stockfish on the system PATH.
6. Checks whether the search failed.
7. Reads the executable path and removes surrounding double quotes.

### Choose a position

```python
board = chess.Board()
fen = input("Enter FEN (or Enter for starting position): ")
if fen != "":
    board = chess.Board(fen)

if board.is_game_over():
    print("Game over:", board.result())
    exit()
```

**Line by line** (numbering refers to the snippet above):

1. Starts from a normal chess board.
2. Reads an optional FEN.
3. Checks whether it is nonempty.
4. Loads that position.
5. Blank separator.
6. Checks if the game is already over.
7. Prints the result.
8. Stops so we do not ask for a move from a finished game.

### Ask Stockfish

```python
engine = chess.engine.SimpleEngine.popen_uci(path)
info = engine.analyse(board, chess.engine.Limit(depth=12))

print("Evaluation from White's perspective:", info["score"].white())
print("Recommended move:", board.san(info["pv"][0]))
engine.quit()
```

**Line by line** (numbering refers to the snippet above):

1. Starts the external executable and opens UCI communication.
2. Analyses the board with a depth-12 search limit; returns a dictionary with results.
3. Blank separator.
4. Converts the engine score to White's perspective (centipawns or mate).
5. Takes the first move of the principal variation and converts it to standard algebraic notation.
6. Closes the engine process.

## 5. Experiments

Compare the engine evaluation with the simple material score. Try depths 5 and 12; the deeper search may take longer. Never use an engine for assistance in a live competitive game.
