from .piece import *

class Board:
    def __init__(self, rows=8, cols=8):
        self.rows = rows
        self.cols = cols
        self.grid = [[None for _ in range(cols)] for _ in range(rows)]
        self.set_board()
        self.display()

    def set_board(self):
        # Setting up a standard chess board
        for col in range(self.cols):
            self.grid[1][col] = Pawn('white')
            self.grid[6][col] = Pawn('black')

        placement = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for col, piece_class in enumerate(placement):
            self.grid[0][col] = piece_class('white')
            self.grid[7][col] = piece_class('black')

        # Fill empty squares with spaces for display purposes
        for row in range(2, 6):
            for col in range(self.cols):
                self.grid[row][col] = ' '

    def display(self):
        color_template = "\033[44m{}\033[0m"
        color_next = True
        print( " ABCDEFGH")
        for idx, row in enumerate(self.grid):
            print_txt = '{}'.format(idx + 1)
            for item in row:
                if color_next:
                    print_txt += color_template.format(str(item))
                    color_next = False
                else:
                    print_txt += str(item)
                    color_next = True
            print(print_txt + '{}'.format(idx + 1))
            color_next = not color_next
        print( " ABCDEFGH")

    def parse_move(self, move):
        move_chars = list(move.strip())
        origin = move_chars[:2]
        destination = move_chars[2:4]
        origin_row, origin_col = self.map_chars_to_indices(origin)
        dest_row, dest_col = self.map_chars_to_indices(destination)
        return origin_row, origin_col, dest_row, dest_col

    def map_chars_to_indices(self, chars):
        cols = 'abcdefgh'  # columns
        row = int(chars[1]) - 1
        col = cols.index(chars[0].lower())
        return row, col

    def move_piece(self, move):
        origin_row, origin_col, dest_row, dest_col = self.parse_move(move)
        self.grid[dest_row][dest_col] = self.grid[origin_row][origin_col]
        self.grid[origin_row][origin_col] = ' '
