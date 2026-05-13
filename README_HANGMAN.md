# Hangman Game

A classic word-guessing game implemented in Python. Try to figure out the hidden word by guessing letters before running out of attempts!

## Features

- 🎮 Interactive command-line gameplay
- 👤 ASCII art hangman display that updates with each incorrect guess
- 📊 Game statistics and feedback
- 🔄 Play multiple rounds
- 🧪 Comprehensive unit tests
- 📝 20+ word bank covering programming and tech terms

## How to Play

### Starting the Game

```bash
python hangman.py
```

### Game Rules

1. A random word is selected (hidden)
2. You have **6 incorrect guesses** before losing
3. Each turn, guess one letter at a time
4. Correct guesses reveal the letter in the word
5. Incorrect guesses count against your remaining attempts
6. Win by guessing all letters before running out of attempts
7. Lose if you run out of attempts before completing the word

### Example Gameplay

```
==================================================
         WELCOME TO HANGMAN!
==================================================

   --------
   |      |
   |
   |
   |
   |
   -

==================================================
Word: _ _ _ _ _ _
Incorrect guesses: None
Remaining guesses: 6
==================================================

Guess a letter: e

✅ Good guess! 'E' is in the word.
Press Enter to continue...
```

## Project Structure

```
CUP-HALF-FULL/
├── hangman.py              # Main game implementation
├── hangman_test.py         # Unit tests
└── README_HANGMAN.md       # This file
```

## Code Overview

### HangmanGame Class

The main class that handles all game logic:

#### Key Methods

- **`__init__(max_guesses=6)`** - Initialize a new game
- **`guess_letter(letter)`** - Process a player's letter guess
- **`display_word()`** - Show current word state with blanks and guessed letters
- **`display_hangman()`** - Return ASCII art showing hangman progress
- **`is_word_complete()`** - Check if player guessed all letters
- **`is_game_over()`** - Check if game has ended
- **`get_game_status()`** - Return 'won', 'lost', or 'playing'
- **`get_stats()`** - Return dictionary of current game statistics

#### Attributes

- **`word`** - The target word (uppercase)
- **`guessed_letters`** - Set of all guessed letters (correct or incorrect)
- **`correct_guesses`** - Set of correctly guessed letters
- **`incorrect_guesses`** - Set of incorrectly guessed letters
- **`remaining_guesses`** - Number of incorrect guesses left

### Word Bank

The game includes 20 programming and technology-related words:

- python, hangman, computer, programming, developer
- algorithm, function, variable, database, network
- javascript, typescript, framework, library, repository
- commit, branch, merge, deployment, debugging

## Running Tests

```bash
python -m unittest hangman_test.py
```

### Test Coverage

The test suite includes:

- ✅ Game initialization
- ✅ Correct and incorrect guesses
- ✅ Duplicate guess handling
- ✅ Invalid input validation
- ✅ Win condition
- ✅ Lose condition
- ✅ Word display logic
- ✅ Hangman ASCII art progression
- ✅ Game statistics

## Customization

### Change Difficulty

Modify the `max_guesses` parameter when creating a game:

```python
game = HangmanGame(max_guesses=8)  # Easier
game = HangmanGame(max_guesses=4)  # Harder
```

### Add Custom Words

Edit the `word_list` in the `HangmanGame.__init__()` method:

```python
self.word_list = [
    'python', 'hangman',
    'your_word_here',  # Add custom words
    'another_word',
]
```

## Example Use Cases

### Using the Game Class in Your Code

```python
from hangman import HangmanGame

# Create a game instance
game = HangmanGame(max_guesses=6)

# Make a guess
result = game.guess_letter('A')
if result['success']:
    print(result['message'])

# Check game state
print(game.display_word())
print(game.get_game_status())
```

## Future Enhancements

- 🌐 Multiplayer support
- 📱 Web-based interface
- 🏆 Leaderboard system
- 📚 Category-based word selection
- 🎯 Difficulty levels
- 🌍 Multi-language support

## License

This project is part of the CUP-HALF-FULL repository.
