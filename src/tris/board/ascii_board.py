"""ASCII representation of the Tic-Tac-Toe board."""

from tris.board.base_board import Board

class AsciiBoard(Board):
    """Board implementation using standard ASCII characters for drawing."""
    
    def __init__(self) -> None:
        """Initialize the ASCII board."""
        super().__init__()
    
    def print_board(self) -> None:
        """Print the board to standard output using ASCII separators."""
        for i in range(0, 9, 3):
            print(f" {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} ")
            if i < 6:
                print("---|---|---")