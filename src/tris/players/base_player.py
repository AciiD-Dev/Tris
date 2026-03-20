"""Base player module for the Tic-Tac-Toe game."""

from abc import ABC, abstractmethod
from tris.board.base_board import Board

class Player(ABC):
    """Abstract base class representing a generic player."""
    
    def __init__(self, name: str) -> None:
        """
        Initialize the player.
        
        Args:
            name (str): The name of the player.
        """
        self.name: str = name
    
    @abstractmethod
    def get_move(self, board: Board, symbol: str) -> int:
        """
        Determine the next move for the player.
        
        Args:
            board (Board): The current game board state.
            symbol (str): The symbol of the player (e.g., 'X' or 'O').
            
        Returns:
            int: The chosen move index (0-8).
        """
        pass
  