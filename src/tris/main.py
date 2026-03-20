"""Main application module for the Tic-Tac-Toe game."""

from tris.players.base_player import Player
from tris.players.human_player import HumanPlayer
from tris.board.base_board import Board
from tris.board.ascii_board import AsciiBoard
from tris.board.unicode_board import UnicodeBoard
from tris.players.cpu_player import CpuPlayer
from tris.players.good_cpu_player import GoodCpuPlayer

class Game:
    """Class responsible for managing the tic-tac-toe game loop and configuration."""
    
    def __init__(self) -> None:
        """Initialize an empty game instance."""
        self.player1: Player | None = None
        self.player2: Player | None = None
        self.board: Board | None = None

    def _get_player(self, player_num: int, symbol: str) -> Player:
        """
        Interactively prompt the user to configure a player.
        
        Args:
            player_num (int): The player number (1 or 2).
            symbol (str): The player's symbol ('X' or 'O').
            
        Returns:
            Player: The configured player instance.
        """
        print(f"\nScegli il tipo per il Giocatore {player_num} ({symbol}):")
        print("1. Umano")
        print("2. CPU Facile (casuale)")
        print("3. CPU Difficile (perfetta)")
        
        while True:
            choice: str = input("Inserisci il numero della tua scelta (1/2/3): ")
            if choice == "1":
                name: str = input(f"Inserisci il nome del Giocatore {player_num} (premi Invio per 'Umano {player_num}'): ")
                return HumanPlayer(name if name else f"Umano {player_num}")
            elif choice == "2":
                return CpuPlayer(f"CPU Facile {player_num}")
            elif choice == "3":
                return GoodCpuPlayer(f"CPU Difficile {player_num}")
            else:
                print("Scelta non valida. Riprova.")

    def setup(self) -> None:
        """Configure the players and the game board via interactive prompts."""
        self.player1 = self._get_player(1, "X")
        self.player2 = self._get_player(2, "O")

        print("\nScegli il tipo di board:")
        print("1. ASCII")
        print("2. Unicode")
        while True:
            board_choice: str = input("Inserisci il numero della tua scelta (1/2): ")
            if board_choice == "1":
                self.board = AsciiBoard()
                break
            elif board_choice == "2":
                self.board = UnicodeBoard()
                break
            else:
                print("Scelta non valida. Riprova.")

    def play(self) -> None:
        """Run the main game loop until win or draw."""
        if not self.player1 or not self.player2 or not self.board:
            print("Setup incomplete. Cannot start game.")
            return

        current_player: Player = self.player1
        while True:
            self.board.print_board()
            my_symbol: str = "X" if current_player == self.player1 else "O"
            move: int = current_player.get_move(self.board, my_symbol)
            if self.board.is_move_valid(move):
                self.board.make_move(move, my_symbol)
                if self.board.check_win():
                    self.board.print_board()
                    print(f"Vittoria di {current_player.name}!")
                    break
                elif self.board.check_draw():
                    self.board.print_board()
                    print("Pareggio!")
                    break
                current_player = self.player2 if current_player == self.player1 else self.player1
            else:
                print("Mossa non valida. Riprova.")

if __name__ == "__main__":
    game: Game = Game()
    game.setup()
    game.play()
  
