from chessbot.pieces import Pieces
from chessbot.fen_converter import FenConverter



state = FenConverter.decode_to_state("8/4K3/8/3B4/8/8/8/6k1 w - - 0 1")
print(state)

fen = FenConverter.encode_to_fen(state)
test = Pieces("B", "w", 27)
test.calc_bishop_moves(test.color, test.location, state)
print(state.castling_rights["K"])

