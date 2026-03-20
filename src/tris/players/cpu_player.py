"""Random CPU player module."""

from tris.players.base_player import Player
from tris.board.base_board import Board
import random
import time

class CpuPlayer(Player):
    """CPU player that makes random valid moves."""
    
    def __init__(self, name: str) -> None:
        """Initialize the random CPU player."""
        super().__init__(name)
    
    def get_move(self, board: Board, symbol: str) -> int:
        """
        Choose a random move from the available spaces.
        
        Args:
            board (Board): The current game board state.
            symbol (str): The symbol of the CPU.
            
        Returns:
            int: A random valid move index.
        """
        print(f"{self.name} sta pensando...")
        time.sleep(1)
        available_moves: list[int] = board.get_available_moves()
        return random.choice(available_moves)