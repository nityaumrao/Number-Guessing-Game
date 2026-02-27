## Number Guessing Game

This is a simple command-line number guessing game written in Python.

The program picks a random number between **1** and **100**, and you must guess it within a limited number of attempts depending on the chosen difficulty level.

### Requirements

- **Python 3.7+**

### How to Run

1. Open a terminal or command prompt.
2. Navigate to the `Number-Guessing-Game` directory:

   ```bash
   cd "d:\projects\Guessing Game\Number-Guessing-Game"
   ```

3. Run the script:

   ```bash
   python number_guessing.py
   ```

### How to Play

1. When the game starts, you will see a welcome message and three difficulty options:
   - `1` – Easy (10 chances)
   - `2` – Medium (5 chances)
   - `3` – Hard (3 chances)
2. Type the number for your chosen difficulty and press Enter.
3. Enter your guesses when prompted:
   - The game will tell you if your guess is **Too low!** or **Too high!**.
   - If you guess correctly, you will see a **Congratulations** message with the number of attempts used.
4. If you use all your chances without guessing the number, the game will reveal the correct number and end.

### Notes

- Make sure you enter valid integers when guessing; otherwise, the program will raise an error.
- You can restart the game at any time by running the script again.

