# Count material from the piece placement part of a FEN.
# Uppercase = White, lowercase = Black.

values = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9, "k": 0}

position = input("Enter FEN (or Enter for starting position): ")
if position == "":
    position = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"

position = position.split()[0]
white = 0
black = 0

for piece in position:
    if piece.lower() in values:
        if piece.isupper():
            white = white + values[piece.lower()]
        else:
            black = black + values[piece]

print("White material:", white)
print("Black material:", black)
print("Material advantage for White:", white - black)
# Material is only one part of a chess evaluation.
