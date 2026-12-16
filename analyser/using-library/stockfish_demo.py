import chess
import chess.engine
import shutil

# Install Stockfish and add stockfish.exe to PATH first.
path = shutil.which("stockfish")
if path is None:
    path = input("Path to stockfish.exe: ").strip('"')

board = chess.Board()
fen = input("Enter FEN (or Enter for starting position): ")
if fen != "":
    board = chess.Board(fen)

if board.is_game_over():
    print("Game over:", board.result())
    exit()

engine = chess.engine.SimpleEngine.popen_uci(path)
info = engine.analyse(board, chess.engine.Limit(depth=12))

print("Evaluation from White's perspective:", info["score"].white())
print("Recommended move:", board.san(info["pv"][0]))
engine.quit()
