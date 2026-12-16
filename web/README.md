# Chess in the browser

## 1. How to run (start here)

Press Windows + R, type `cmd`, press Enter. Enter the project folder (adjust the path if you copied it to your own computer):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\web"
python --version
```

The tested workstation uses Python **3.14.0 (64-bit)**. Install Python and enable Add Python to PATH if the command is missing. If necessary use `py -3.14` instead of `python` throughout.

Install the tested library versions once, if missing:

```bat
python -m pip install Flask==3.1.3 python-chess==1.999 chess==1.11.2
```

If other projects need incompatible packages, create a separate environment first with `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat`. NumPy 2.5.5 can conflict with older OpenCV; these examples do not use OpenCV.

```bat
python app.py
```

Leave the terminal open and visit http://127.0.0.1:5001 in your browser. Try e2e4, e7e5, an illegal move, and Reset. The webpage is rendered by Flask; do not open index.html directly.

Stop a running server or animation with Ctrl+C. Run a file with `python filename.py`, not `python -m filename.py`.

## 2. Files and responsibilities

- `app.py` stores the board, processes form submissions and generates a table of piece symbols.
- [templates/index.html](templates/README.md) contains the HTML layout, CSS and Jinja instructions.
- The board is stored in memory: restarting Python resets the game. This is one shared local board, not a multi-user online service.

## 3. Python walkthrough

### Set up Flask and chess

```python
import chess
from flask import Flask, render_template, request

app = Flask(__name__)
board = chess.Board()
```

**Line by line** (numbering within this snippet):

1. Imports the chess rules library.
2. Imports the Flask application class, template renderer and incoming request object.
3. Blank separator.
4. Creates the local web application; __name__ helps Flask locate templates.
5. Creates the starting board, shared by requests to this running process.

### Handle a page visit or a submitted form

```python
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        if request.form.get("reset"):
            board.reset()
        else:
            try:
                board.push_uci(request.form["move"].strip().lower())
            except ValueError:
                message = "Illegal move. Try again."
```

**Line by line** (numbering within this snippet):

1. Registers a URL handler. GET displays the page; POST sends form data.
2. Defines the function called for this URL.
3. Starts with no error message.
4. Blank separator.
5. Only changes the game when the form was submitted.
6. Checks whether the reset button was pressed.
7. Restores the starting position.
8. Otherwise the Move button was used.
9. Starts an exception-handling block.
10. Reads the move field, removes surrounding whitespace, lowercases it and applies the move if legal.
11. Catches invalid input.
12. Sets an error message to show in HTML.

### Convert the board to display rows

```python
rows = []
for rank in range(7, -1, -1):
    row = []
    for file in range(8):
        piece = board.piece_at(chess.square(file, rank))
        if piece is None:
            row.append("")
        else:
            row.append(piece.unicode_symbol())
    rows.append(row)
```

**Line by line** (numbering within this snippet):

1. Creates an empty list for the eight rows.
2. Loops over rank indices 7 down to 0 so White is at the bottom.
3. Starts a fresh row.
4. Visits column indices 0 to 7.
5. Converts coordinates into a chess-library square and finds the piece on it.
6. Checks whether the square is empty.
7. Adds an empty string.
8. Otherwise there is a piece.
9. Adds its Unicode chess symbol.
10. Stores the completed row.

### Return HTML and start the server

```python
    turn = "White" if board.turn else "Black"
    return render_template("index.html", rows=rows, turn=turn,
                           message=message, result=board.result())

app.run(port=5001)
```

**Line by line** (numbering within this snippet):

1. Chooses the name of the side to move.
2. Renders index.html, passing the rows and current turn.
3. Also passes the error message and game result.
4. Blank separator.
5. Starts the local Flask server on port 5001, distinct from tennis on port 5000.

## 4. Follow the data

Browser -> POST form -> home() -> board.push_uci() -> rows -> render_template() -> browser.

Try adding `board.is_check()` to the values passed to the template. The HTML guide explains how to display it.
