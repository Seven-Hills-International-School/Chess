# Chess analyser — learning progression

## 1. How to run (start here)

Press Windows + R, type `cmd`, press Enter. Enter the project folder (adjust the path if you copied it to your own computer):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\analyser"
python --version
```

The tested workstation uses Python **3.14.0 (64-bit)**. Install Python and enable Add Python to PATH if the command is missing. If necessary use `py -3.14` instead of `python` throughout.

Install the tested library versions once, if missing:

```bat
python -m pip install python-chess==1.999 chess==1.11.2
```

If other projects need incompatible packages, create a separate environment first with `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat`. NumPy 2.5.5 can conflict with older OpenCV; these examples do not use OpenCV.

```bat
cd using-python-vanilla
python main.py
```

Press Enter to evaluate the starting position. The vanilla version needs no libraries.

Stop a running server or animation with Ctrl+C. Run a file with `python filename.py`, not `python -m filename.py`.

## 2. Files and responsibilities

- [using-python-vanilla](using-python-vanilla/README.md): a FEN material counter.
- [using-library](using-library/README.md): legal moves and position features, plus optional Stockfish.

## 3. Compare the ideas

```python
values = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9, "k": 0}
print(values["q"])
```

Line 1 creates a mapping from piece letters to point values. Line 2 retrieves the value of a queen (9). A material advantage is a simple heuristic; it cannot tell you whether a position is winning.

In the library version, `board.legal_moves.count()` counts legal moves. Stockfish searches positions instead of merely counting pieces. See the linked guide for installation and detailed code. Stockfish is not currently on PATH; its demo has not been tested with a real engine binary.
