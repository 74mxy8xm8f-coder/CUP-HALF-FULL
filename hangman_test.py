import unittest
from hangman import HangmanGame


class TestHangmanGame(unittest.TestCase):
    """Unit tests for the Hangman game."""
    
    def setUp(self):
        """Set up a fresh game instance for each test."""
        self.game = HangmanGame(max_guesses=6)
    
    def test_game_initialization(self):
        """Test that the game initializes correctly."""
        self.assertIsNotNone(self.game.word)
        self.assertEqual(self.game.max_guesses, 6)
        self.assertEqual(self.game.remaining_guesses, 6)
        self.assertEqual(len(self.game.guessed_letters), 0)
    
    def test_correct_guess(self):
        """Test guessing a correct letter."""
        # Force a word for testing
        self.game.word = 'PYTHON'
        result = self.game.guess_letter('P')
        
        self.assertTrue(result['success'])
        self.assertIn('P', self.game.correct_guesses)
        self.assertEqual(self.game.remaining_guesses, 6)
    
    def test_incorrect_guess(self):
        """Test guessing an incorrect letter."""
        self.game.word = 'PYTHON'
        initial_guesses = self.game.remaining_guesses
        result = self.game.guess_letter('Z')
        
        self.assertFalse(result['success'])
        self.assertIn('Z', self.game.incorrect_guesses)
        self.assertEqual(self.game.remaining_guesses, initial_guesses - 1)
    
    def test_duplicate_guess(self):
        """Test guessing the same letter twice."""
        self.game.word = 'PYTHON'
        self.game.guess_letter('P')
        result = self.game.guess_letter('P')
        
        self.assertFalse(result['success'])
        self.assertIn('already guessed', result['message'])
    
    def test_invalid_input(self):
        """Test invalid input handling."""
        result = self.game.guess_letter('12')
        self.assertFalse(result['success'])
        self.assertIn('single letter', result['message'])
    
    def test_win_condition(self):
        """Test winning the game."""
        self.game.word = 'CAT'
        self.game.guess_letter('C')
        self.game.guess_letter('A')
        self.game.guess_letter('T')
        
        self.assertTrue(self.game.is_word_complete())
        self.assertEqual(self.game.get_game_status(), 'won')
    
    def test_lose_condition(self):
        """Test losing the game."""
        self.game.word = 'CAT'
        for letter in 'BDEFGHIJKLMNOPQRSTVWXYZ':
            self.game.guess_letter(letter)
            if self.game.remaining_guesses == 0:
                break
        
        self.assertEqual(self.game.remaining_guesses, 0)
        self.assertEqual(self.game.get_game_status(), 'lost')
    
    def test_display_word(self):
        """Test word display with hidden letters."""
        self.game.word = 'PYTHON'
        display = self.game.display_word()
        self.assertEqual(display, '_ _ _ _ _ _')
        
        self.game.guess_letter('P')
        display = self.game.display_word()
        self.assertIn('P', display)
    
    def test_hangman_display(self):
        """Test hangman ASCII art display changes with guesses."""
        initial_display = self.game.display_hangman()
        
        self.game.word = 'CAT'
        for i in range(5):
            self.game.guess_letter(chr(90 - i))  # Z, Y, X, W, V
        
        final_display = self.game.display_hangman()
        self.assertNotEqual(initial_display, final_display)
    
    def test_get_stats(self):
        """Test getting game statistics."""
        self.game.word = 'PYTHON'
        stats = self.game.get_stats()
        
        self.assertIn('word', stats)
        self.assertIn('display', stats)
        self.assertIn('incorrect_guesses', stats)
        self.assertIn('remaining_guesses', stats)
        self.assertIn('status', stats)


if __name__ == '__main__':
    unittest.main()
