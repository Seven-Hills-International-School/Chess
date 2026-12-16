# A board and piece movement, using only Python lists.
# This is a first exercise, not a complete chess rules engine.

board = [
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR")
]

while True:
    for row in range(8):
        print(8 - row, " ".join(board[row]))
    print("  a b c d e f g h")

    move = input("Move (e2e4) or quit: ").lower()
    if move == "quit":
        break

    if len(move) != 4:
        print("Use four characters.")
        continue

    if move[0] not in "abcdefgh" or move[2] not in "abcdefgh":
        print("Invalid column.")
        continue
    if move[1] not in "12345678" or move[3] not in "12345678":
        print("Invalid row.")
        continue

    c1 = ord(move[0]) - ord("a")
    r1 = 8 - int(move[1])
    c2 = ord(move[2]) - ord("a")
    r2 = 8 - int(move[3])

    if board[r1][c1] == "." or (r1 == r2 and c1 == c2):
        print("Choose a piece and a different square.")
        continue

    board[r2][c2] = board[r1][c1]
    board[r1][c1] = "."
