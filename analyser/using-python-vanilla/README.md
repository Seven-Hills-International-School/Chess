# Chess analyser — material without libraries

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\analyser\using-python-vanilla"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. No external packages are needed; everything is built into Python.

4. Run:

```bat
python main.py
```

Press Enter to evaluate the initial position (39 points per side), or enter `4k3/8/8/8/8/8/8/3QK3 w - - 0 1` (White has a queen).

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

A FEN is a text representation of a chess position. Its first field describes the pieces, rank by rank, separated by slashes. Digits represent consecutive empty squares. Uppercase pieces are White and lowercase pieces are Black.

This example counts material only. It does not validate the FEN or predict a winning move. The [beginner](variant-beginner/README.md) and [naive](variant-naive/README.md) folders are currently empty extension points.

## 3. Code walkthrough

### Set values and read a position

```python
values = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9, "k": 0}

position = input("Enter FEN (or Enter for starting position): ")
if position == "":
    position = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"

position = position.split()[0]
white = 0
black = 0
```

**Line by line** (numbering refers to the snippet above):

1. Creates a dictionary mapping each piece symbol to its conventional material value. Kings have no material value in this exercise.
2. Blank separator.
3. Reads a FEN string.
4. Checks whether the user simply pressed Enter.
5. Uses the standard starting placement as a fallback.
6. Blank separator.
7. Splits the FEN at whitespace and keeps only the piece-placement field.
8. Starts White's total at zero.
9. Starts Black's total at zero.

### Count each piece

```python
for piece in position:
    if piece.lower() in values:
        if piece.isupper():
            white = white + values[piece.lower()]
        else:
            black = black + values[piece]
```

**Line by line** (numbering refers to the snippet above):

1. Visits each character of the placement string.
2. Checks whether the character represents a piece. Slashes and digits are ignored.
3. Checks whether the piece belongs to White.
4. Looks up its lowercase symbol and adds its value to White.
5. Otherwise it is a Black piece.
6. Adds its value to Black.

### Output

```python
print("White material:", white)
print("Black material:", black)
print("Material advantage for White:", white - black)
```

**Line by line** (numbering refers to the snippet above):

1. Displays White's total.
2. Displays Black's total.
3. Subtracts Black from White. A positive result favours White in material only.

## 4. Experiment

Remove a White pawn from the FEN and compare the totals. A position with more material can still be losing or checkmated; material is a heuristic, not a proof.
