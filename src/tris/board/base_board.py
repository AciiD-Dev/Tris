"""Base board module for the Tic-Tac-Toe game."""

from abc import ABC, abstractmethod

class Board(ABC):
    """Abstract base class representing a tic-tac-toe board."""
    
    def __init__(self) -> None:
        """Initialize an empty board with 9 spaces."""
        self.board: list[str] = [" " for _ in range(9)]
    
    @abstractmethod
    def print_board(self) -> None:
        """Print the current state of the board."""
        pass
    
    def check_win(self) -> bool:
        """
        Check if there is a winner on the board.
        
        Returns:
            bool: True if a winning combination is found, False otherwise.
        """
        winning_combinations: list[tuple[int, int, int]] = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != " ":
                return True
        return False
    
    def check_draw(self) -> bool:
        """
        Check if the game is a draw (no empty spaces left).
        
        Returns:
            bool: True if the board is full and there's no winner, False otherwise.
        """
        return " " not in self.board
    
    def make_move(self, move: int, player: str) -> bool:
        """
        Place a player's symbol on the board at the specified position.
        
        Args:
            move (int): The index (0-8) where the move should be made.
            player (str): The symbol of the player (e.g., 'X' or 'O').
            
        Returns:
            bool: True if the move was successfully made, False otherwise.
        """
        if 0 <= move <= 8 and self.board[move] == " ":
            self.board[move] = player
            return True
        return False
    
    def get_available_moves(self) -> list[int]:
        """
        Get a list of all available (empty) positions on the board.
        
        Returns:
            list[int]: A list of indices corresponding to empty spaces.
        """
        return [i for i, cell in enumerate(self.board) if cell == " "]
    
    def is_move_valid(self, move: int) -> bool:
        """
        Check if a given move is valid (within bounds and space is empty).
        
        Args:
            move (int): The index of the move to check.
            
        Returns:
            bool: True if the move is valid, False otherwise.
        """
        return 0 <= move <= 8 and self.board[move] == " "
  