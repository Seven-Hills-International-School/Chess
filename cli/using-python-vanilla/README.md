# Chess CLI — Python lists

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\cli\using-python-vanilla"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. No external packages are needed; everything is built into Python.

4. Run:

```bat
python main.py
```

Type `e2e4`, then `e7e5`, then `quit`. Uppercase letters represent White and lowercase letters represent Black.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

`main.py` creates a board, prints it, reads a coordinate, checks its format and moves a piece. This is a matrix exercise; it does not enforce chess rules, turns or valid captures.

## 3. Code walkthrough

### Represent the board

```python
board = [
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR")
]
```

**Line by line** (numbering refers to the snippet above):

1. Creates the outer list. Each element is a row.
2. Black back rank: list converts the string into eight individual characters.
3. Black pawns.
4. Empty rank 6; each dot is one square.
5. Empty rank 5.
6. Empty rank 4.
7. Empty rank 3.
8. White pawns.
9. White back rank.
10. Closes the outer list. The board has 8 rows and 8 columns.

### Display and input

```python
while True:
    for row in range(8):
        print(8 - row, " ".join(board[row]))
    print("  a b c d e f g h")

    move = input("Move (e2e4) or quit: ").lower()
    if move == "quit":
        break
```

**Line by line** (numbering refers to the snippet above):

1. Repeats the game until we explicitly stop it.
2. Visits row indices 0 to 7.
3. Prints rank 8 to 1; join inserts spaces between pieces.
4. Prints the column labels.
5. Blank line separates the display from input.
6. Reads a string and converts it to lowercase.
7. Tests whether the player asked to quit.
8. Leaves the while loop.

### Validate the input

```python
if len(move) != 4:
    print("Use four characters.")
    continue

if move[0] not in "abcdefgh" or move[2] not in "abcdefgh":
    print("Invalid column.")
    continue
if move[1] not in "12345678" or move[3] not in "12345678":
    print("Invalid row.")
    continue
```

**Line by line** (numbering refers to the snippet above):

1. Checks that there are four characters before indexing.
2. Explains the expected format.
3. Skips the rest of the current iteration.
4. Blank separator.
5. Tests the first and third characters (columns).
6. Explains the column problem.
7. Returns to the next board display.
8. Tests the second and fourth characters (ranks).
9. Explains the rank problem.
10. Skips the invalid move.

### Convert coordinates and move

```python
c1 = ord(move[0]) - ord("a")
r1 = 8 - int(move[1])
c2 = ord(move[2]) - ord("a")
r2 = 8 - int(move[3])

if board[r1][c1] == "." or (r1 == r2 and c1 == c2):
    print("Choose a piece and a different square.")
    continue

board[r2][c2] = board[r1][c1]
board[r1][c1] = "."
```

**Line by line** (numbering refers to the snippet above):

1. Converts the starting column letter into an index (a=0, e=4).
2. Converts the starting rank into a row index (rank 2 becomes 6).
3. Converts the destination column.
4. Converts the destination rank (rank 4 becomes 4).
5. Blank separator.
6. Rejects an empty starting square or identical start/end.
7. Explains the problem.
8. Skips the move.
9. Blank separator.
10. Copies the piece to the destination (overwriting its previous content).
11. Empties the starting square.

## 4. Try it yourself

For e2e4, trace r1=6, c1=4, r2=4, c2=4. Print these variables before moving. Try adding a check to stop a player from taking their own piece.
