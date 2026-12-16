import pandas as pd
import time
import os

# A moving object in a two-dimensional DataFrame.
rows = 10
columns = 20
screen = pd.DataFrame(".", index=range(rows), columns=range(columns))

row = 0
column = 0
dy = 1
dx = 1

try:
    while True:
        screen.iloc[row, column] = "DVD"
        os.system("cls" if os.name == "nt" else "clear")
        print(screen.to_string(index=False, header=False))
        time.sleep(0.15)

        screen.iloc[row, column] = "."
        if row + dy == rows or row + dy < 0:
            dy = -dy
        if column + dx == columns or column + dx < 0:
            dx = -dx

        row = row + dy
        column = column + dx
except KeyboardInterrupt:
    print("Stopped.")
