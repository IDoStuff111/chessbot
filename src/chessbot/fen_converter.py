class FenConverter:
  def __init__ (self):
    pass

  @staticmethod
  def encode_to_fen (board_state):
    fen_string = ""
    for row in board_state:
      blank_space_counter = 0
      for square in row:
        if square == "":
          blank_space_counter += 1
        else:
          if blank_space_counter > 0:
            fen_string += str(blank_space_counter)
          blank_space_counter = 0
          fen_string += str(square)
      if blank_space_counter > 0:
        fen_string += str(blank_space_counter)
      fen_string += "/"
    return fen_string[0:-1]

  @staticmethod
  def decode_from_fen (fen_string):
    board_state = {

    }
   # for row in fen_string:
     # for char in row:


  board_state = []




  #rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1