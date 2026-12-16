# Chess CLI — NumPy matrix

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\cli\using-numpy"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. Install these exact library versions if missing (once per environment):

```bat
python -m pip install numpy==2.5.5
```

4. Run:

```bat
python main.py
```

Enter `e2e4`, `e7e5`, then `quit`. Watch the pawn counts.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

It reproduces the list-based board using a two-dimensional NumPy array. It validates coordinate format and counts pieces; it does not enforce chess rules. Compare it with [the list version](../using-python-vanilla/README.md).

## 3. Code walkthrough

### Import and build the matrix

```python
import numpy as np

board = np.array([
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR")
])
```

**Line by line** (numbering refers to the snippet above):

1. Imports NumPy and names it np.
2. Blank separator.
3. Creates a two-dimensional array from the following list of rows.
4. Black back rank.
5. Black pawns.
6. Empty rank 6.
7. Empty rank 5.
8. Empty rank 4.
9. Empty rank 3.
10. White pawns.
11. White back rank.
12. Closes the list and the np.array call.

### Loop and validate

```python
while True:
    print(board)
    move = input("Move (e2e4) or quit: ").lower()
    if move == "quit":
        break

    if len(move) != 4:
        continue
    if move[0] not in "abcdefgh" or move[2] not in "abcdefgh":
        continue
    if move[1] not in "12345678" or move[3] not in "12345678":
        continue
```

**Line by line** (numbering refers to the snippet above):

1. Repeats until quit.
2. Displays the array.
3. Reads and normalises the command.
4. Checks for quit.
5. Stops the loop.
6. Blank separator.
7. Checks length before reading individual characters.
8. Skips an invalid command.
9. Checks both column letters.
10. Skips invalid columns.
11. Checks both rank digits.
12. Skips invalid ranks.

### Move and count

```python
c1 = ord(move[0]) - ord("a")
r1 = 8 - int(move[1])
c2 = ord(move[2]) - ord("a")
r2 = 8 - int(move[3])

if board[r1, c1] == "." or (r1 == r2 and c1 == c2):
    continue

board[r2, c2] = board[r1, c1]
board[r1, c1] = "."

print("White pawns:", np.count_nonzero(board == "P"))
print("Black pawns:", np.count_nonzero(board == "p"))
```

**Line by line** (numbering refers to the snippet above):

1. Starting column index.
2. Starting row index.
3. Destination column index.
4. Destination row index.
5. Blank separator.
6. Checks the source and rejects a move to the same square.
7. Returns to the next iteration.
8. Blank separator.
9. Copies a piece using NumPy's row, column syntax.
10. Empties the old square.
11. Blank separator.
12. Compares every cell with P, producing True or False, then counts True values.
13. Does the same for lowercase p.

## 4. Experiments

Try printing `board.shape`, `board[6]` and `board == "P"`. Count queens instead of pawns. A NumPy array differs from a nested Python list because it provides operations over the whole matrix.
