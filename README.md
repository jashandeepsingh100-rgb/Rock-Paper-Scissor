# Rock Paper Scissors - Python Game

A simple command-line Rock Paper Scissors game built with Python.

## Project Structure

```
rps_game/
│
├── main.py       # Entry point - run this file to start the game
├── game.py       # Core game loop and round management
├── player.py     # Player and Computer classes
├── rules.py      # Game rules (who beats whom)
└── ui.py         # All input/output and display functions
```

## How to Run

```bash
python main.py
```

## How to Play

1. Run the game using the command above.
2. Type `rock`, `paper`, or `scissors` and press Enter.
3. The computer will randomly pick its choice.
4. The winner of the round is displayed along with the score.
5. Choose to play again or quit after each round.
6. Type `quit` at any time to exit.

## Rules

- Rock beats Scissors
- Scissors beats Paper
- Paper beats Rock
- Same choice = Draw

