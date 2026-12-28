from src.chessbot.board_state import BoardState
from math import floor
class Pieces:
    def __init__(self, piece_type, color, location):
        #char: either PpNnBbRrQqKk
        self.piece_type = piece_type
        self.color = color
        self.location = location
        self.possible_moves = []

    def is_friendly_piece(self, piece):
        #checks if they have different cases
        if piece == " ":
            return False
        return self.piece_type.islower() == piece.islower()

    def is_enemy_piece(self, piece):
        #literally just for pawns because pawns can capture enemy pieces but cant
        #capture empty spaces
        if piece == " ":
            return False
        return not self.piece_type.islower() == piece.islower()

    def add_move(self, start_square, end_square, what_is_on_end_square):
        if not self.is_friendly_piece(what_is_on_end_square):
            if start_square < 10:
                start_square = f"0{start_square}"
            if end_square < 10:
                end_square = f"0{end_square}"
            self.possible_moves.append(f"{start_square}{end_square}")

    def pawn_add_move(self, start_square, end_square, pawn_current_rank):
        #put pawn_end_rank only if the piece is a pawn
        if start_square < 10:
            start_square = f"0{start_square}"
        if end_square < 10:
            end_square = f"0{end_square}"
        if pawn_current_rank == 6:
            self.possible_moves.append(f"{start_square}{end_square}q")
            self.possible_moves.append(f"{start_square}{end_square}r")
            self.possible_moves.append(f"{start_square}{end_square}b")
            self.possible_moves.append(f"{start_square}{end_square}n")
        else:
            self.possible_moves.append(f"{start_square}{end_square}")

    #add en passant for this
    def calc_pawn_moves(self, color, location, board_state):
        # white is -1 because the array starts with a8 from whites POV as 0 and reads
        # right and down
        file = location % 8
        can_move_right = True
        can_move_left = True
        if color == "b":
            sign = 1
            if file == 0:
                can_move_right = False
            elif file == 7:
                can_move_left = False
        else:
            sign = -1
            if file == 0:
                can_move_left = False
            elif file == 7:
                can_move_right = False

        rank = int(sign * (floor(location / 8) - 3.5) + 3.5)

        #basic step
        if board_state.pieces[location + (8 * sign)] == " ":
            self.pawn_add_move(location, location + (8 * sign), rank)
            #double step
            if rank == 1 and board_state.pieces[location + (16 * sign)] == " ":
                self.pawn_add_move(location, location + (16 * sign), 2)
        #left capture
        if self.is_enemy_piece(board_state.pieces[location + (9 * sign)]) and can_move_left:
            self.pawn_add_move(location, location + (9 * sign),rank)
        #right capture
        if self.is_enemy_piece(board_state.pieces[location + (7 * sign)]) and can_move_right:
            self.pawn_add_move(location, location + (7 * sign), rank)

    def calc_knight_moves(self, color, location, board_state):
        file = location % 8
        rank = 7 - floor(location / 8)
        #goes from bottom left to top right regardless of color
        if file < 7 and rank > 1:
            self.add_move(location, location + 17, board_state.pieces[location + 17])
        if file > 0 and rank > 1:
            self.add_move(location, location + 15, board_state.pieces[location + 15])
        if file < 6 and rank > 0:
            self.add_move(location, location + 10, board_state.pieces[location + 10])
        if file > 1 and rank > 0:
            self.add_move(location, location + 6, board_state.pieces[location + 6])
        if file > 0 and rank < 6:
            self.add_move(location, location - 17, board_state.pieces[location - 17])
        if file < 7 and rank < 6:
            self.add_move(location, location - 15, board_state.pieces[location - 15])
        if file > 1 and rank < 7:
            self.add_move(location, location - 10, board_state.pieces[location - 10])
        if file < 6 and rank < 7:
            self.add_move(location, location - 6, board_state.pieces[location - 6])

    def sliding_piece_calc(self, bound, step, location, board_state):
        for i in range(location + step, location + ((bound + 1) * step), step):
            if board_state[i] == " ":
                self.add_move(location, i, board_state[i])
            else:
                if self.is_enemy_piece(board_state[i]):
                    self.add_move(location, i, board_state[i])
                break

    def calc_bishop_moves(self, color, location, board_state):
        file = location % 8
        rank = 7 - floor(location / 8)
        #down-left
        self.sliding_piece_calc(min(rank, file), 7, location, board_state.pieces)
        #down-right
        self.sliding_piece_calc(min(rank, 7 - file), 9, location, board_state.pieces)
        #up-left
        self.sliding_piece_calc(min(7 - rank, file), -9, location, board_state.pieces)
        #up-right
        self.sliding_piece_calc(min(7 - rank, 7 - file), -7, location, board_state.pieces)

    def calc_rook_moves(self, color, location, board_state):
        file = location % 8
        rank = 7 - floor(location / 8)
        #down
        self.sliding_piece_calc(rank, 8, location, board_state.pieces)
        #up
        self.sliding_piece_calc(7 - rank, -8, location, board_state.pieces)
        #right
        self.sliding_piece_calc(7 - file, 1, location, board_state.pieces)
        #left
        self.sliding_piece_calc(file, -1, location, board_state.pieces)

    def calc_queen_moves(self, color, location, board_state):
        self.calc_bishop_moves(color, location, board_state)
        self.calc_rook_moves(color, location, board_state)

    def calc_king_moves(self, color, location, board_state):
        file = location % 8
        rank = 7 - floor(location / 8)
        if file < 7 and rank > 0:
            self.add_move(location, location + 9, board_state.pieces[location + 9])
        if rank > 0:
            self.add_move(location, location + 8, board_state.pieces[location + 8])
        if file > 0 and rank > 0:
            self.add_move(location, location + 7, board_state.pieces[location + 7])
        if file < 7:
            self.add_move(location, location + 1, board_state.pieces[location + 1])
        if file > 0:
            self.add_move(location, location - 1, board_state.pieces[location - 1])
        if file < 7 and rank < 7:
            self.add_move(location, location - 7, board_state.pieces[location - 7])
        if rank < 7:
            self.add_move(location, location - 8, board_state.pieces[location - 8])
        if file > 0 and rank < 7:
            self.add_move(location, location - 9, board_state.pieces[location - 9])

    def is_square_attacked(self, location, board_state):
        pass

    def calc_moves(self, color, location, board_state):
        pass
