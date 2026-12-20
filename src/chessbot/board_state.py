class BoardState:
  def __init__ (self, pieces, turn, castling_rights, en_passant_square, fifty_move_rule, move_number):
    self.pieces = pieces
    self.turn = turn
    self.castling_rights = castling_rights
    self.en_passant_square = en_passant_square
    self.fifty_move_rule = fifty_move_rule
    self.move_number = move_number

