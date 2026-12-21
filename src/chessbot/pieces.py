from src.chessbot.board_state import BoardState
class Pieces:
  def __init__(self, piece_type, color, file, rank):
    self.piece_type = piece_type
    self.color = color
    self.rank = rank
    self.file = file
    self.possible_moves = []

  def turn_move_into_pgn_notation(self, rank, file):
    pass
  def calc_moves(self, piece_name, color, file, rank):
    pass

  def pawn_promotion_check(self, color, future_file, future_rank,is_capture):
    if (color == "w" and future_rank == 8) or (color == "b" and future_rank == 1):
      if is_capture:
        self.possible_moves.append(f"x{future_file}{future_rank}=Q")
        self.possible_moves.append(f"x{future_file}{future_rank}=R")
        self.possible_moves.append(f"x{future_file}{future_rank}=B")
        self.possible_moves.append(f"x{future_file}{future_rank}=N")
      else:
        self.possible_moves.append(f"{future_file}{future_rank}=Q")
        self.possible_moves.append(f"{future_file}{future_rank}=R")
        self.possible_moves.append(f"{future_file}{future_rank}=B")
        self.possible_moves.append(f"{future_file}{future_rank}=N")
      return True
    return False

  def calc_pawn_moves(self, color, file, rank, board_state):
    if color == "w":
      #basic step
      if board_state.pieces[8 - (rank + 1)][file - 1] == " ":
        #pawn promotion check
        if rank == 7:
          self.pawn_promotion_check(color, file, rank + 1, False)
        else:
          self.possible_moves.append(f"{file}{rank + 1}")

        #pawn double move
        if board_state.pieces[8 - (rank + 2)][file] == " " and rank == 2:
          self.possible_moves.append(f"{file}{rank + 2}")

      #right capture
      if self.file < 8:
        if board_state.pieces[8 - (rank + 1)][(file - 1) + 1].islower():
          if rank == 7:
            self.pawn_promotion_check(color, file + 1, rank + 1, True)
          else:
            self.possible_moves.append(f"x{file + 1}{rank + 1}")

      #left capture
      if self.file > 1:
        if board_state.pieces[8 - (rank + 1)][(file - 1) - 1].islower():
          if rank == 7:
            self.pawn_promotion_check(color, file - 1, rank + 1, True)
          else:
            self.possible_moves.append(f"x{file - 1}{rank + 1}")
    elif color == "b":
      # basic step
      if board_state.pieces[8 - (rank - 1)][file - 1] == " ":
        # pawn promotion check
        if rank == 2:
          self.pawn_promotion_check(color, file, rank - 1, False)
        else:
          self.possible_moves.append(f"{file}{rank - 1}")

        # pawn double move
        if board_state.pieces[8 - (rank - 2)][file] == " " and rank == 7:
          self.possible_moves.append(f"{file}{rank - 2}")

      # right capture
      if self.file < 8:
        if board_state.pieces[8 - (rank - 1)][(file - 1) + 1].islower():
          if rank == 7:
            self.pawn_promotion_check(color, file + 1, rank - 1, True)
          else:
            self.possible_moves.append(f"x{file + 1}{rank - 1}")

      # left capture
      if self.file > 1:
        if board_state.pieces[8 - (rank + 1)][(file - 1) - 1].islower():
          if rank == 7:
            self.pawn_promotion_check(color,file - 1, rank - 1, True)
          else:
            self.possible_moves.append(f"x{file - 1}{rank - 1}")
