from src.chessbot.board_state import BoardState

class FenConverter:
  def __init__ (self):
    pass

  @staticmethod
  def encode_to_fen (board_state: BoardState):
    pieces_arr = board_state.pieces
    rows = []
    for i in range(8):
      row = ""
      blanks = 0
      for j in range(8):
        piece = pieces_arr[i * 8 + j]
        if piece == " ":
          blanks += 1
        else:
          if blanks:
            row += str(blanks)
          row += piece
          blanks = 0
      if blanks:
        row += str(blanks)
      rows.append(row)

    pieces = "/".join(rows)

    castling_rights = ""
    for piece, allowed in board_state.castling_rights.items():
      if allowed:
        castling_rights += piece

    return (
      f"{pieces} {board_state.turn} {castling_rights} {board_state.en_passant_square} "
      f"{board_state.fifty_move_rule} {board_state.move}"
    )


  @staticmethod
  def decode_to_state(fen_string: str):
    all_parts = fen_string.split(" ")

    pieces = []
    for piece in all_parts[0]:
      if piece == "/":
        pass
      elif piece.isdigit():
        for i in range(int(piece)):
          pieces.append(" ")
      else:
        pieces.append(piece)

    castling_rights = {
      "K": "K" in all_parts[2],
      "Q": "Q" in all_parts[2],
      "k": "k" in all_parts[2],
      "q": "q" in all_parts[2],
    }

    return BoardState(pieces, all_parts[1], castling_rights, all_parts[3], all_parts[4], all_parts[5])

  #rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
  #rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR