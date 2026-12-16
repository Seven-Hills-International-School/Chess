import pandas as pd
import chess

board = chess.Board()

while not board.is_game_over():
    # Display the chess position as a DataFrame.
    rows = str(board).splitlines()
    squares = []
    for row in rows:
        squares.append(row.split())

    table = pd.DataFrame(squares, columns=list("abcdefgh"),
                         index=range(8, 0, -1))
    print(table)

    move = input("Move (e2e4) or quit: ")
    if move == "quit":
        break

    try:
        board.push_uci(move)
    except ValueError:
        print("Illegal move.")

print(board)
print("Result:", board.result())
