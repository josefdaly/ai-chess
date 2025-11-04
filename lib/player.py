from abc import ABC, abstractmethod

class Player(ABC):
    @abstractmethod
    def get_move(self):
        pass

class HumanPlayer:
    def __init__(self, name):
        self.name = name

    def get_move(self):
        move = input(f"{self.name}, enter your move: ")
        return move

class AIPlayer:
    def __init__(self, name, url, difficulty='easy'):
        self.name = name
        self.difficulty = difficulty
        self.url = url

    def get_move(self):
        
        return move