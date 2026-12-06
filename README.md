# Number Guessing Game (Python)

A simple command-line number guessing game written in Python. The program generates a random secret integer and guides the player with hints until they find the correct number.

## Features
- **Random Number Generation:** Picks a secret number using Python's built-in `random` module.
- **Input Validation:** Verifies user input with `.isdigit()` before converting with `int()` to prevent crashes from non-numeric entries.
- **Interactive Hints:** Provides immediate feedback (`Too low` or `Too high`) after each guess.
- **Attempt Counter:** Tracks and displays the total number of valid attempts upon winning.

## How to Run
1. Make sure Python 3 is installed on your system.
2. Run the script from your terminal:
   ```bash
   python number-guessing-game.py
   
