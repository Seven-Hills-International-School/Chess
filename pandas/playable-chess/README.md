# Pandas — playable chess

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\pandas\playable-chess"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. Install these exact library versions if missing (once per environment):

```bat
python -m pip install pandas==3.0.2 numpy==2.5.5 python-chess==1.999 chess==1.11.2
```

4. Run:

```bat
python main.py
```

Enter `e2e4`, `e7e5`, then `quit`. The board will appear as a labelled table.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

The chess library is responsible for rules and state. Pandas only displays the current board. A new table is built after each move.

## 3. Code walkthrough

### Start the game

```python
import pandas as pd
import chess

board = chess.Board()
```

**Line by line** (numbering refers to the snippet above):

1. Imports Pandas for table display.
2. Imports chess for the rules.
3. Blank separator.
4. Creates the standard board.

### Turn the board into a table

```python
while not board.is_game_over():
    # Display the chess position as a DataFrame.
    rows = str(board).splitlines()
    squares = []
    for row in rows:
        squares.append(row.split())

    table = pd.DataFrame(squares, columns=list("abcdefgh"),
                         index=range(8, 0, -1))
    print(table)
```

**Line by line** (numbering refers to the snippet above):

1. Repeats while the game is in progress.
2. Comment explains the next block; Python ignores it.
3. Converts the board to text and splits it into eight lines.
4. Creates an empty list for the rows.
5. Visits each row of text.
6. Splits at whitespace and adds the eight piece symbols as a list.
7. Blank separator.
8. Builds a DataFrame and names its columns a through h.
9. Labels the rows 8 down to 1 (the stop value 0 is excluded).
10. Prints the labelled table.

### Play a move

```python
    move = input("Move (e2e4) or quit: ")
    if move == "quit":
        break

    try:
        board.push_uci(move)
    except ValueError:
        print("Illegal move.")

print(board)
print("Result:", board.result())
```

**Line by line** (numbering refers to the snippet above):

1. Reads a coordinate move.
2. Checks for quit.
3. Stops the loop.
4. Blank separator.
5. Begins an exception-handling block.
6. Validates and applies the move using chess.
7. Catches invalid moves.
8. Prints an error and allows the next iteration.
9. Blank separator.
10. Displays the final board.
11. Displays the game result (* if unfinished).

## 4. Experiments

Print `table.loc[2, "e"]` to inspect e2. Print `table.iloc[6, 4]` to access the same square by integer position. Change the display without changing chess rules.
