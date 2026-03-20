"""Perfect CPU player module using Newell and Simon's rules."""

from tris.players.base_player import Player
from tris.board.base_board import Board
import time

class GoodCpuPlayer(Player):
    """CPU player that plays perfectly according to Newell and Simon."""
    
    def __init__(self, name: str) -> None:
        """Initialize the perfect CPU player."""
        super().__init__(name)
    
    def get_move(self, board: Board, symbol: str) -> int:
        """
        Determine the perfect move using heuristic rules.
        
        Args:
            board (Board): The current game board state.
            symbol (str): The symbol of the CPU.
            
        Returns:
            int: The chosen optimal move index.
        """
        print(f"{self.name} sta pensando (Good CPU)...")
        time.sleep(1)

        opp_symbol: str = "O" if symbol == "X" else "X"
        board_state: list[str] = board.board
        available_moves: list[int] = board.get_available_moves()
        
        def simulate_move(b: list[str], move: int, sym: str) -> list[str]:
            """Simulate a move on a copy of the board."""
            new_b: list[str] = b.copy()
            new_b[move] = sym
            return new_b
            
        def is_win(b: list[str], sym: str) -> bool:
            """Check if the given board has a win for the symbol."""
            winning_combinations: list[tuple[int, int, int]] = [
                (0, 1, 2), (3, 4, 5), (6, 7, 8),
                (0, 3, 6), (1, 4, 7), (2, 5, 8),
                (0, 4, 8), (2, 4, 6)
            ]
            for combo in winning_combinations:
                if b[combo[0]] == b[combo[1]] == b[combo[2]] == sym:
                    return True
            return False
            
        def is_fork(b: list[str], move: int, sym: str) -> bool:
            """Check if a move creates a fork (multiple winning threats)."""
            nb: list[str] = simulate_move(b, move, sym)
            winning_threats: int = 0
            for m in [i for i, c in enumerate(nb) if c == " "]:
                if is_win(simulate_move(nb, m, sym), sym):
                    winning_threats += 1
            return winning_threats >= 2

        # 1. Win
        for move in available_moves:
            if is_win(simulate_move(board_state, move, symbol), symbol):
                return move

        # 2. Block
        for move in available_moves:
            if is_win(simulate_move(board_state, move, opp_symbol), opp_symbol):
                return move

        # 3. Fork
        for move in available_moves:
            if is_fork(board_state, move, symbol):
                return move
                
        # 4. Block opponent's fork
        opp_forks = [m for m in available_moves if is_fork(board_state, m, opp_symbol)]
        if len(opp_forks) == 1:
            return opp_forks[0]
        elif len(opp_forks) > 1:
            for move in available_moves:
                nb = simulate_move(board_state, move, symbol)
                my_threats = [m for m in available_moves if m != move and is_win(simulate_move(nb, m, symbol), symbol)]
                if len(my_threats) > 0:
                    forced_block = my_threats[0]
                    if forced_block not in opp_forks:
                        return move
            return opp_forks[0]

        # 5. Center
        if 4 in available_moves:
            return 4
            
        # 6. Opposite corner
        corners = [(0, 8), (2, 6), (6, 2), (8, 0)]
        for c1, c2 in corners:
            if board_state[c1] == opp_symbol and c2 in available_moves:
                return c2
                
        # 7. Empty corner
        for move in [0, 2, 6, 8]:
            if move in available_moves:
                return move
                
        # 8. Empty side
        for move in [1, 3, 5, 7]:
            if move in available_moves:
                return move
                
        return available_moves[0]
