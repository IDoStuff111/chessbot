from src.chessbot.board_state import BoardState

class FenConverter:
  def __init__ (self):
    pass

  @staticmethod
  def encode_to_fen (board_state: BoardState):
    fen_string = ""
    for row in board_state.pieces:
      blank_space_counter = 0
      for square in row:
        if square == " ":
          blank_space_counter += 1
        else:
          if blank_space_counter > 0:
            fen_string += str(blank_space_counter)
          blank_space_counter = 0
          fen_string += str(square)
      if blank_space_counter > 0:
        fen_string += str(blank_space_counter)
      fen_string += "/"
    fen_string = fen_string[0:-1]
    fen_string += f" {board_state.turn}"
    castling_rights = ""
    for right, has_right in board_state.castling_rights.items():
      if has_right:
        castling_rights += right
    fen_string += (
      f" {castling_rights} {board_state.en_passant_square}"
      f" {board_state.fifty_move_rule} {board_state.move}"
    )
    return fen_string


  @staticmethod
  def decode_to_state(fen_string: str):
    all_parts = fen_string.split(" ")
    rows = all_parts[0].split("/")

    pieces = [[], [], [], [], [], [], [], []]
    for i in range(len(rows)):
      for j in range(len(rows[i])):
        if rows[i][j].isdigit():
          for k in range(int(rows[i][j])):
            pieces[i].append(" ")
        else:
          pieces[i].append(rows[i][j])

    castling_rights = {
      "K": False,
      "Q": False,
      "k": False,
      "q": False,
    }

    if "K" in all_parts[2]:
      castling_rights["K"] = True
    if "Q" in all_parts[2]:
      castling_rights["Q"] = True
    if "k" in all_parts[2]:
      castling_rights["k"] = True
    if "q" in all_parts[2]:
      castling_rights["q"] = True

    return BoardState(pieces, all_parts[1], castling_rights, all_parts[3], all_parts[4], all_parts[5])

  #rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
  #rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR