class Pieces:
  def __init__(self, piece_type, color, rank, file):
    self.type = piece_type
    self.color = color
    self.rank = rank
    self.file = file
    self.possible_moves = []

  def turn_move_into_pgn_notation(self, rank, file):
    pass
  def calc_moves(self, piece_name, color, file, rank):
    pass

  def pawn_promotion_check(self, color, future_file, future_rank,is_capture):
    if color == "w" and future_rank == 8:
      if is_capture:
        self.possible_moves.append(f"{future_file}{future_rank + 1}=Q")
        self.possible_moves.append(f"{future_file}{future_rank + 1}=R")
        self.possible_moves.append(f"{future_file}{future_rank + 1}=B")
        self.possible_moves.append(f"{future_file}{future_rank + 1}=N")
      else:
        self.possible_moves.append(f"x{future_file}{future_rank + 1}=Q")
        self.possible_moves.append(f"x{future_file}{future_rank + 1}=R")
        self.possible_moves.append(f"x{future_file}{future_rank + 1}=B")
        self.possible_moves.append(f"x{future_file}{future_rank + 1}=N")

  def calc_pawn_moves(self, color, file, rank, board_state):
    if color == "w":
      if board_state[8 - (rank + 1)][file] == "":
        self.possible_moves.append(f"{file}{rank + 1}")
        #pawn double move
        if board_state[8 - (rank + 2)][file] == "" and rank == 2:
          self.possible_moves.append(f"{file}{rank + 2}")
      #right capture
      if self.file < 8:
        if board_state[8 - (rank + 1)][(file - 1) + 1].islower():
          self.possible_moves.append(f"x{(file - 1) + 1}{rank + 1}")
      #left capture
      if self.file > 1:
        if board_state[8 - (rank + 1)][(file - 1) -1].islower():
          self.possible_moves.append(f"x{(file - 1) -1}{rank + 1}")
      #pawn promotion


    elif color == "b":
      if board_state[7 - rank][file] == "":
