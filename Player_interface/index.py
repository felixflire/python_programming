import abc
import random

class Player(abc.ABC):
    def __init__(self):
        # Initialize attributes
        self.moves = []
        self.position = (0, 0)
        self.path = [self.position]

    def make_move(self):
        # Select a random move from the moves list
        move = random.choice(self.moves)
        
        # Calculate new coordinates (current + move)
        new_x = self.position[0] + move[0]
        new_y = self.position[1] + move[1]
        
        # Update position attribute
        self.position = (new_x, new_y)
        
        # Append to path and return
        self.path.append(self.position)
        return self.position

    @abc.abstractmethod
    def level_up(self):
        pass

class Pawn(Player):
    def __init__(self):
        super().__init__()
        # Initial moves: up, down, left, right
        self.moves = [(0, 1), (0, -1), (-1, 0), (1, 0)]

    def level_up(self):
        # Add diagonal movements: (1, 1), (1, -1), (-1, 1), (-1, -1)
        diagonal_moves = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        self.moves.extend(diagonal_moves)
