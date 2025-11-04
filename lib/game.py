import os

from .board import Board
from .player import HumanPlayer, AIPlayer

class Game:
    def __init__(self):
        self.board = Board()
        self.white_player = HumanPlayer(name="Player 1")
        self.black_player = AIPlayer(name="Computer")
        self.active_player = self.white_player
        self.game_over = False
        self.moves = []

    def switch_player(self):
        self.active_player = self.white_player if self.active_player == self.black_player else self.white_player

    def play_game(self):
        while not self.game_over:
            os.system('clear')
            self.board.display()
            print(f"{self.active_player.name}'s turn")
            move = self.active_player.get_move()
            self.board.move_piece(move)
            self.switch_player()