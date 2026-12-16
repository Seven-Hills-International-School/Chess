import chess

board = chess.Board()

while not board.is_game_over():
    print(board)
    print("White to move" if board.turn else "Black to move")
    move = input("Move (e2e4) or quit: ")

    if move == "quit":
        break

    try:
        board.push_uci(move)
    except ValueError:
        print("Illegal move. Try again.")

print(board)
print("Result:", board.result())
