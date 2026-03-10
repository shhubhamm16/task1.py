import random

def display_hangman(incorrect_guesses):
    """Display hangman stages based on incorrect guesses"""
    stages = [
        """
           ------
           |    |
           |
           |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |    |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   /
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |
        --------
        """
    ]
    return stages[incorrect_guesses]

def display_word(word, guessed_letters):
    """Display the word with guessed letters revealed and unguessed letters as underscores"""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman():
    """Main game function"""
    # List of 5 predefined words
    words = ["python", "hangman", "coding", "developer", "programming"]
    
    # Select a random word
    word = random.choice(words).lower()
    
    # Initialize game variables
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6
    
    print("\n" + "="*50)
    print("🎮 WELCOME TO HANGMAN GAME! 🎮")
    print("="*50)
    print(f"\nYou have {max_incorrect} incorrect guesses allowed.")
    print("Guess the word one letter at a time!\n")
    
    # Main game loop
    while incorrect_guesses < max_incorrect:
        # Display current hangman stage
        print(display_hangman(incorrect_guesses))
        
        # Display the word progress
        print("\nWord: " + display_word(word, guessed_letters))
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")
        
        # Check if player has won
        if all(letter in guessed_letters for letter in word):
            print("\n" + "="*50)
            print("🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(f"The word was: {word.upper()}")
            print("="*50 + "\n")
            return
        
        # Get player input
        guess = input("\nEnter a letter: ").lower()
        
        # Validate input
        if len(guess) != 1:
            print("❌ Please enter only one letter!")
            continue
        
        if not guess.isalpha():
            print("❌ Please enter a valid letter!")
            continue
        
        if guess in guessed_letters:
            print("❌ You already guessed that letter!")
            continue
        
        # Add guess to guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word:
            print(f"✅ Good guess! '{guess.upper()}' is in the word!")
        else:
            incorrect_guesses += 1
            print(f"❌ Sorry! '{guess.upper()}' is not in the word.")
    
    # Player lost - ran out of guesses
    print(display_hangman(incorrect_guesses))
    print("\n" + "="*50)
    print("💀 GAME OVER! YOU LOST! 💀")
    print(f"The word was: {word.upper()}")
    print("="*50 + "\n")

def main():
    """Main function to run the game with replay option"""
    while True:
        play_hangman()
        
        # Ask if player wants to play again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing Hangman! Goodbye!\n")
            break

if __name__ == "__main__":
    main()
