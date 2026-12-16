# Pandas — bouncing DVD

## 1. How to run (start here)

1. Open Command Prompt: press Windows + R, type `cmd`, press Enter.
2. Enter this folder (replace the path if you copied the project elsewhere):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\pandas\dvd-demo"
python --version
```

The school workstation uses **Python 3.14.0 (64-bit)**. If `python` is not found, install Python and enable Add Python to PATH. If several versions are installed, use `py -3.14` instead of `python` throughout.

3. Install these exact library versions if missing (once per environment):

```bat
python -m pip install pandas==3.0.2 numpy==2.5.5
```

4. Run:

```bat
python main.py
```

A label moves diagonally through a 10 by 20 grid. Press Ctrl+C to stop.

Use `Ctrl+C` to stop a running program. Do not write `python -m main.py`; a filename is run as `python main.py`.

## 2. What the file does

The program treats a DataFrame as a screen, updates one cell, waits, then clears and redraws. A direction changes sign when the next position would leave the screen.

## 3. Code walkthrough

### Create the screen

```python
import pandas as pd
import time
import os

rows = 10
columns = 20
screen = pd.DataFrame(".", index=range(rows), columns=range(columns))

row = 0
column = 0
dy = 1
dx = 1
```

**Line by line** (numbering refers to the snippet above):

1. Imports Pandas.
2. Imports the standard time library for delays.
3. Imports operating-system utilities.
4. Blank separator.
5. Sets the screen height.
6. Sets the screen width.
7. Creates a table of dots with numbered row and column labels.
8. Blank separator.
9. Starts at the top row.
10. Starts at the left column.
11. Sets vertical movement to one row downward per frame.
12. Sets horizontal movement to one column rightward per frame.

### Draw and wait

```python
try:
    while True:
        screen.iloc[row, column] = "DVD"
        os.system("cls" if os.name == "nt" else "clear")
        print(screen.to_string(index=False, header=False))
        time.sleep(0.15)

        screen.iloc[row, column] = "."
```

**Line by line** (numbering refers to the snippet above):

1. Starts a block so Ctrl+C can be handled gracefully.
2. Repeats the animation.
3. Writes DVD at the current integer row and column.
4. Runs cls on Windows or clear on other systems.
5. Prints the DataFrame without row or column headings.
6. Pauses for 0.15 seconds.
7. Blank separator.
8. Restores the cell to a dot before updating its location.

### Bounce and stop

```python
        if row + dy == rows or row + dy < 0:
            dy = -dy
        if column + dx == columns or column + dx < 0:
            dx = -dx

        row = row + dy
        column = column + dx
except KeyboardInterrupt:
    print("Stopped.")
```

**Line by line** (numbering refers to the snippet above):

1. Predicts whether the next row is outside the grid.
2. Reverses vertical direction.
3. Predicts whether the next column is outside the grid.
4. Reverses horizontal direction.
5. Blank separator.
6. Moves vertically.
7. Moves horizontally.
8. Catches the Ctrl+C interruption outside the loop.
9. Prints a friendly exit message.

## 4. Experiments

Change rows, columns, the delay or the initial directions. Try drawing a second independently moving label. The screen width is measured in cells, not pixels.
