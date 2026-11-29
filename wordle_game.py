"""Guess a hidden five-letter word in six tries."""

import random


WORD_LENGTH = 5
MAX_GUESSES = 6
WORDS = (
    "apple",
    "brave",
    "chair",
    "dance",
    "earth",
    "flame",
    "grape",
    "hotel",
    "ivory",
    "joker",
    "lemon",
    "magic",
    "noble",
    "ocean",
    "piano",
    "queen",
    "river",
    "stone",
    "tiger",
    "unity",
    "vivid",
    "water",
    "xenon",
    "young",
    "zebra",
)


def score_guess(secret, guess):
    """Return G for a correct position, Y for misplaced, and . for absent."""
    secret = secret.lower()
    guess = guess.lower()
    result = ["." for _ in range(WORD_LENGTH)]
    remaining = {}

    for index, (secret_letter, guess_letter) in enumerate(zip(secret, guess)):
        if secret_letter == guess_letter:
            result[index] = "G"
        else:
            remaining[secret_letter] = remaining.get(secret_letter, 0) + 1

    for index, guess_letter in enumerate(guess):
        if result[index] == "G":
            continue
        if remaining.get(guess_letter, 0) > 0:
            result[index] = "Y"
            remaining[guess_letter] -= 1

    return "".join(result)


def evaluate_guess(secret, guess):
    """Compatibility alias for score_guess."""
    return score_guess(secret, guess)


def display_clue(guess, clue, output_func=print):
    """Print a guess and its clue in a compact terminal format."""
    label = {"G": "CORRECT", "Y": "WRONG POSITION", ".": "NOT IN WORD"}
    output_func("  " + " ".join(letter.upper() for letter in guess))
    output_func("  " + " ".join(label[value].replace(" ", "-") for value in clue))


def get_guess(input_func=input, output_func=print):
    """Read a valid five-letter guess or q to quit."""
    while True:
        guess = input_func("Enter a five-letter guess (or q to quit): ").strip().lower()
        if guess == "q":
            return None
        if len(guess) == WORD_LENGTH and guess.isalpha():
            return guess
        output_func("Please enter exactly five letters.")


def run_game(seed=None, input_func=input, output_func=print):
    """Play one round of Wordle and return whether the word was guessed."""
    rng = random.Random(seed)
    secret = rng.choice(WORDS)

    output_func("\n=== Wordle ===")
    output_func("Guess the hidden five-letter word in six tries.")
    output_func("G = correct position | Y = wrong position | . = not in word")

    for attempt in range(1, MAX_GUESSES + 1):
        guess = get_guess(input_func, output_func)
        if guess is None:
            output_func(f"You quit. The word was {secret.upper()}.")
            return False

        clue = score_guess(secret, guess)
        output_func(f"\nAttempt {attempt}/{MAX_GUESSES}")
        display_clue(guess, clue, output_func)

        if guess == secret:
            output_func(f"You solved it in {attempt} guess(es)!")
            return True

        output_func(f"Guesses remaining: {MAX_GUESSES - attempt}")

    output_func(f"Out of guesses! The word was {secret.upper()}.")
    return False


def main():
    """Run the Wordle menu."""
    print("=== Wordle ===")

    while True:
        print("\nOptions:")
        print("1. Play")
        print("2. Exit")
        choice = input("\nEnter choice (1/2): ").strip()

        if choice == "1":
            run_game()
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again not in ("y", "yes"):
                print("Thanks for playing!")
                break
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please choose 1 or 2.")


if __name__ == "__main__":
    main()
