
---

# Number Guessing Game

A simple command-line game where the computer randomly selects a number between 1 and 100, and the player has to guess it. The game provides a limited number of chances to guess the correct number, depending on the selected difficulty level.

---

## Features:

* Choose from 3 difficulty levels: **Easy**, **Medium**, or **Hard**.
* The computer randomly generates a secret number between 1 and 100.
* You will have a set number of chances to guess the number based on your chosen difficulty level.
* The game provides feedback, indicating whether the guessed number is higher or lower than the secret number.
* You are prompted to play again after each round.

---

## How to Play:

1. **Start the Game**: The game will first display a welcome message and ask you to choose the difficulty level.

   * **Easy**: 10 chances to guess
   * **Medium**: 5 chances to guess
   * **Hard**: 3 chances to guess
2. **Guess the Number**: Enter your guess (a number between 1 and 100). You will receive feedback:

   * If your guess is too low, the game will tell you to guess higher.
   * If your guess is too high, the game will tell you to guess lower.
   * If you guess correctly, you win!
3. **End of Game**: When the game ends (either because you guessed the number correctly or you ran out of chances), you will be asked if you'd like to play again.
4. **Exit**: If you don't want to play again, type "no" and the game will end.

---

## Installation:

1. Make sure you have **Python** installed (version 3.0 or higher).
2. Clone or download the repository to your local machine.
3. Open the terminal and navigate to the project directory.
4. Run the game using the command:

   ```
   python number_guessing_game.py
   ```

---

## Example:

### Sample Output:

```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You will have a limited number of chances to guess the correct number.
Let's get started!

Please choose your difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)
Enter your choice (1, 2, or 3): 2
Great you have 5 to guess the correct number all the best!

Enter your guess (5 chances left): 50
Incorrect! The number is greater than your guess.

Enter your guess (4 chances left): 75
Incorrect! The number is less than your guess.

Enter your guess (3 chances left): 60
Incorrect! The number is greater than your guess.

Enter your guess (2 chances left): 68
Congratulations! You guessed the correct number in 4 attempts.

Do you want to play again? (yes/no): no
Thanks for playing! Goodbye.
```

---

## Contributing:

Feel free to fork the repository, make changes, and create a pull request. Contributions are always welcome!

---

## License:

This project is open-source and available under the MIT License.

---

## 😄 Made by Lakshit Verma

---
Project URL 
https://roadmap.sh/projects/number-guessing-game
