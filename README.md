# Tris (Tic-Tac-Toe Python)

A complete console-based Python implementation of the classic Tic-Tac-Toe game, strictly developed following Python best practices.

## Features

- **Any Matchup Combination**: You can freely configure who controls "X" and "O" (Human vs CPU, Human vs Human, or even CPU vs CPU).
- **Two AI Difficulty Levels**:
  - *Easy CPU*: Makes moves by randomly selecting an empty space.
  - *Hard CPU*: Implements the perfect player algorithm based on the heuristic rules formulated by **Newell and Simon (1972)** (checking for blocks, winning moves, and forks). A match against this CPU, when playing optimally, will always inevitably result in a draw.
- **Terminal UI**: Interactively choose whether to display a classic ASCII board (`---|---|---`) or a polished variant using Unicode box-drawing characters (`───┼───┼───`).

## Project Structure and Architecture
The project leverages robust Object-Oriented Programming (OOP) principles. It makes extensive use of Type Hinting (e.g., `str`, `list[int]`) and every function is properly documented with standard docstrings.

- `src/tris/main.py`: The entry point of the game. General game orchestration is handled by the `Game` class.
- `src/tris/players/`: Contains the Human and CPU variants, which all implement the abstract `Player` interface.
- `src/tris/board/`: Contains the board rendering options that inherit the abstraction implemented in `base_board.py`.

## How to Play
Requirements: **Python 3.x**

Start the project's entry-point script directly:
```bash
python3 src/tris/main.py
```
Follow the on-screen prompts to configure the players and start the match!
