import chess

board = chess.Board()
fen = input("Enter FEN (or Enter for starting position): ")
if fen != "":
    board = chess.Board(fen)

print(board)
print("Check:", board.is_check())
print("Checkmate:", board.is_checkmate())
print("Legal moves:", board.legal_moves.count())

values = {1: 1, 2: 3, 3: 3, 4: 5, 5: 9, 6: 0}
white = 0
black = 0

for piece in values:
    white = white + len(board.pieces(piece, chess.WHITE)) * values[piece]
    black = black + len(board.pieces(piece, chess.BLACK)) * values[piece]

print("White material:", white)
print("Black material:", black)

print("Available captures:")
for move in board.legal_moves:
    if board.is_capture(move):
        print(move)
