# Pandas — from an animation to chess

## 1. How to run (start here)

Press Windows + R, type `cmd`, press Enter. Enter the project folder (adjust the path if you copied it to your own computer):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\pandas"
python --version
```

The tested workstation uses Python **3.14.0 (64-bit)**. Install Python and enable Add Python to PATH if the command is missing. If necessary use `py -3.14` instead of `python` throughout.

Install the tested library versions once, if missing:

```bat
python -m pip install numpy==2.5.5 pandas==3.0.2 python-chess==1.999 chess==1.11.2
```

If other projects need incompatible packages, create a separate environment first with `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat`. NumPy 2.5.5 can conflict with older OpenCV; these examples do not use OpenCV.

```bat
cd dvd-demo
python main.py
```

Stop the animation with Ctrl+C. Then `cd ..`, `cd playable-chess`, `python main.py`. The animation uses only Pandas and built-in Python libraries.

Stop a running server or animation with Ctrl+C. Run a file with `python filename.py`, not `python -m filename.py`.

## 2. Two examples

- [dvd-demo](dvd-demo/README.md): uses a DataFrame as a tiny terminal screen, changing one cell per frame.
- [playable-chess](playable-chess/README.md): uses a DataFrame to display a board maintained by python-chess.

## 3. Core concept

```python
import pandas as pd
screen = pd.DataFrame(".", index=range(3), columns=range(4))
screen.iloc[1, 2] = "DVD"
print(screen)
```

Line 1 imports the library. Line 2 creates a 3-by-4 table of dots. Line 3 modifies the cell in row index 1 and column index 2. Line 4 prints the table. Both projects use this two-dimensional idea, but only the chess library enforces chess rules.

Read the linked guides for code snippets and line-by-line explanations.
