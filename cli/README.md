# Chess CLI — learning progression

## 1. How to run (start here)

Press Windows + R, type `cmd`, press Enter. Enter the project folder (adjust the path if you copied it to your own computer):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\cli"
python --version
```

The tested workstation uses Python **3.14.0 (64-bit)**. Install Python and enable Add Python to PATH if the command is missing. If necessary use `py -3.14` instead of `python` throughout.

Install the tested library versions once, if missing:

```bat
python -m pip install numpy==2.5.5 python-chess==1.999 chess==1.11.2
```

If other projects need incompatible packages, create a separate environment first with `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat`. NumPy 2.5.5 can conflict with older OpenCV; these examples do not use OpenCV.

```bat
cd using-python-vanilla
python main.py
```

Enter e2e4, then quit. To select a different example, return with `cd ..`, then enter its folder. The vanilla version needs no packages.

Stop a running server or animation with Ctrl+C. Run a file with `python filename.py`, not `python -m filename.py`.

## 2. Three ways to represent a game

- [using-python-vanilla](using-python-vanilla/README.md): lists, indexing and coordinate conversion.
- [using-numpy](using-numpy/README.md): a matrix, array indexing and counting.
- [using-python-chess](using-python-chess/README.md): legal moves, turns and game results.

## 3. Compare the core lines

```python
board[r2][c2] = board[r1][c1]  # nested Python list
board[r2, c2] = board[r1, c1]  # NumPy array
board.push_uci(move)           # chess library
```

Line 1 uses two list indices. Line 2 uses one NumPy indexing operation with two indices. Line 3 delegates a complete, validated move to the library. These are three alternative examples, not lines to run together.

The first two are matrix demos, not complete chess implementations. Open each linked README for the full walkthrough.
