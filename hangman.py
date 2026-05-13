import random
import os

class HangmanGame:
    """
    A classic Hangman word-guessing game implementation.
    
    The player has a limited number of guesses to figure out a hidden word
    by guessing letters one at a time.
    """
    
    def __init__(self, max_guesses=6):
        """Initialize the Hangman game.
        
        Args:
            max_guesses (int): Maximum number of incorrect guesses allowed (default: 6)
        """
        self.word_list = [
            'python', 'hangman', 'computer', 'programming', 'developer',
            'algorithm', 'function', 'variable', 'database', 'network',
            'javascript', 'typescript', 'framework', 'library', 'repository',
            'commit', 'branch', 'merge', 'deployment', 'debugging'
        ]
        
        self.word = random.choice(self.word_list).upper()
        self.guessed_letters = set()
        self.correct_guesses = set()
        self.incorrect_guesses = set()
        self.max_guesses = max_guesses
        self.remaining_guesses = max_guesses
        
    def display_word(self):
        """Return the current state of the word with guessed letters revealed."""
        display = ''
        for letter in self.word:
            if letter in self.correct_guesses:
                display += letter + ' '
            else:
                display += '_ '
        return display.strip()
    
    def display_hangman(self):
        """Display ASCII art of the hangman based on remaining guesses."""
        stages = [
            '''   --------
   |      |
   |
   |
   |
   |
   -''',
            '''   --------
   |      |
   |      O
   |
   |
   |
   -''',
            '''   --------
   |      |
   |      O
   |      |
   |
   |
   -''',
            '''   --------
   |      |
   |      O
   |     \\|
   |
   |
   -''',
            '''   --------
   |      |
   |      O
   |     \\|/
   |
   |
   -''',
            '''   --------
   |      |
   |      O
   |     \\|/
   |      |
   |
   -''',
            '''   --------
   |      |
   |      O
   |     \\|/
   |      |
   |     / \\
   -'''
        ]
        return stages[self.max_guesses - self.remaining_guesses]
    
    def guess_letter(self, letter):
        """Process a letter guess.
        
        Args:
            letter (str): The letter to guess (will be converted to uppercase)
            
        Returns:
            dict: Contains 'success', 'message', and 'game_over' status
        """
        letter = letter.upper()
        
        # Validate input
        if len(letter) != 1 or not letter.isalpha():
            return {
                'success': False,
                'message': '❌ Please enter a single letter.',
                'game_over': False
            }
        
        # Check if already guessed
        if letter in self.guessed_letters:
            return {
                'success': False,
                'message': f"❌ You've already guessed '{letter}'.",
                'game_over': False
            }
        
        self.guessed_letters.add(letter)
        
        # Check if letter is in word
        if letter in self.word:
            self.correct_guesses.add(letter)
            return {
                'success': True,
                'message': f"✅ Good guess! '{letter}' is in the word.",
                'game_over': False
            }
        else:
            self.incorrect_guesses.add(letter)
            self.remaining_guesses -= 1
            return {
                'success': False,
                'message': f"❌ Sorry! '{letter}' is not in the word.",
                'game_over': False
            }
    
    def is_word_complete(self):
        """Check if all letters in the word have been guessed."""
        return set(self.word) == self.correct_guesses
    
    def is_game_over(self):
        """Check if the game has ended (win or loss)."""
        return self.is_word_complete() or self.remaining_guesses == 0
    
    def get_game_status(self):
        """Return the current game status."""
        if self.is_word_complete():
            return 'won'
        elif self.remaining_guesses == 0:
            return 'lost'
        else:
            return 'playing'
    
    def get_stats(self):
        """Return game statistics."""
        return {
            'word': self.word,
            'display': self.display_word(),
            'incorrect_guesses': ', '.join(sorted(self.incorrect_guesses)) or 'None',
            'remaining_guesses': self.remaining_guesses,
            'status': self.get_game_status()
        }


def play_game():
    """Main game loop for playing Hangman."""
    print('\n' + '='*50)
    print('         WELCOME TO HANGMAN!')
    print('='*50 + '\n')
    
    game = HangmanGame(max_guesses=6)
    
    while not game.is_game_over():
        os.system('clear' if os.name == 'posix' else 'cls')
        
        print(game.display_hangman())
        print('\n' + '='*50)
        print(f'Word: {game.display_word()}')
        print(f'Incorrect guesses: {game.incorrect_guesses or "None"}')
        print(f'Remaining guesses: {game.remaining_guesses}')
        print('='*50 + '\n')
        
        guess = input('Guess a letter: ').strip()
        result = game.guess_letter(guess)
        print(f"\n{result['message']}")
        input('Press Enter to continue...')
    
    # Game over
    os.system('clear' if os.name == 'posix' else 'cls')
    print(game.display_hangman())
    print('\n' + '='*50)
    
    if game.is_word_complete():
        print('🎉 YOU WON! 🎉')
        print(f'The word was: {game.word}')
    else:
        print('💀 GAME OVER! 💀')
        print(f'The word was: {game.word}')
    
    print('='*50 + '\n')
    
    # Ask to play again
    if input('Do you want to play again? (yes/no): ').strip().lower() in ['yes', 'y']:
        play_game()
    else:
        print('Thanks for playing! Goodbye! 👋\n')


if __name__ == '__main__':
    play_game()
