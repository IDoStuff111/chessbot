from chessbot.fen_converter import FenConverter
from chessbot.pieces import Pieces

board_state = \
  [
    ["r", "n", "b", "q", "k", "b", "n", "r"],
    ["p", "p", "p", "p", "p", "p", "p", "p"],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    ["P", "P", "P", "P", "P", "P", "P", "P"],
    ["R", "N", "B", "Q", "K", "B", "N", "R"]
  ]

state = FenConverter.decode_to_state("rnbqbn2/pppp1Ppp/1k6/8/8/8/PPPP1PPP/RNBQKBNR w KQ - 0 1")
print(state)

fen = FenConverter.encode_to_fen(state)
print(fen)


pieces = Pieces("pawn", "w", 6, 7)

possible_moves = pieces.calc_pawn_moves("w", 6, 7, state)
print(pieces.possible_moves)