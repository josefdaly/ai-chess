class Piece:
    def __init__(self, color):
        self.color = color

class King(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2654'
        return '\u265A'
    
class Queen(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2655'
        return '\u265B'
    
class Rook(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2656'
        return '\u265C'
    
class Bishop(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2657'
        return '\u265D'
    
class Knight(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2658'
        return '\u265E'
    
class Pawn(Piece):
    def __str__(self):
        if self.color == 'white':
            return '\u2659'
        return '\u265F'
    
