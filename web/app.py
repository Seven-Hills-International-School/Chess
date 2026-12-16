import chess
from flask import Flask, render_template, request

app = Flask(__name__)
board = chess.Board()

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

    turn = "White" if board.turn else "Black"
    return render_template("index.html", rows=rows, turn=turn,
                           message=message, result=board.result())

app.run(port=5001)
