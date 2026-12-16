import numpy as np

# The same board exercise, now as a NumPy matrix.
# Piece movement only: chess rules are not checked.
board = np.array([
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR")
])

while True:
    print(board)
    move = input("Move (e2e4) or quit: ").lower()
    if move == "quit":
        break

    if len(move) != 4:
        continue
    if move[0] not in "abcdefgh" or move[2] not in "abcdefgh":
        continue
    if move[1] not in "12345678" or move[3] not in "12345678":
        continue

    c1 = ord(move[0]) - ord("a")
    r1 = 8 - int(move[1])
    c2 = ord(move[2]) - ord("a")
    r2 = 8 - int(move[3])

    if board[r1, c1] == "." or (r1 == r2 and c1 == c2):
        continue

    board[r2, c2] = board[r1, c1]
    board[r1, c1] = "."

    print("White pawns:", np.count_nonzero(board == "P"))
    print("Black pawns:", np.count_nonzero(board == "p"))
