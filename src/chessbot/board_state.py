class BoardState:
  def __init__ (self, pieces, turn, castling_rights, en_passant_square, fifty_move_rule, move_number):
    self.pieces = pieces
    self.turn = turn
    self.castling_rights = castling_rights
    self.en_passant_square = en_passant_square
    self.fifty_move_rule = fifty_move_rule
    self.move = move_number

  def __str__ (self):
    return (
      f"Pieces: {self.pieces}\n"
      f"Turn: {self.turn}\n"
      f"Castling Rights: {self.castling_rights}\n"
      f"En Passant Square: {self.en_passant_square}\n"
      f"Fifty Move: {self.fifty_move_rule}\n"
      f"Move Number: {self.move}"
    )