"""Human player module."""

from tris.players.base_player import Player
from tris.board.base_board import Board

class HumanPlayer(Player):
    """Player controlled by human input via CLI."""
    
    def __init__(self, name: str) -> None:
        """Initialize the human player."""
        super().__init__(name)
    
    def get_move(self, board: Board, symbol: str) -> int:
        """
        Prompt the human player for a move.
        
        Args:
            board (Board): The current game board state.
            symbol (str): The symbol of the player.
            
        Returns:
            int: The chosen valid move index.
        """
        while True:
            try:
                move: int = int(input(f"{self.name}, inserisci la tua mossa: "))
                if 0 <= move <= 8:
                    return move
                else:
                    print("Mossa non valida. Inserisci un numero tra 0 e 8.")
            except ValueError:
                print("Mossa non valida. Inserisci un numero.")

