import time
import random
 

def typing_test(text):
    """Tests the user's typing speed and accuracy.

    Args:
    text: The text to be typed.

    Returns:
    A tuple containing the typing speed (words per minute) and accuracy (percentage).
    """
    print("Type the following text:\n")
    print(text)
    input("Press Enter when you are ready to start...")

    start_time = time.time()
    user_input = input("\nStart typing: ")
    end_time = time.time()

    time_elapsed = end_time - start_time
    word_count = len(text.split())
    typed_word_count = len(user_input.split())

    # Calculate typing speed (words per minute)
    words_per_minute = (typed_word_count / time_elapsed) * 60

    # Calculate accuracy
    correct_characters = 0
    for i in range(min(len(text), len(user_input))):
        if text[i] == user_input[i]:
            correct_characters += 1
    accuracy = (correct_characters / len(text)) * 100

    return words_per_minute, accuracy


def main():
    """Main function to run the typing test application."""

    # Sample texts for the typing test
    texts = [
        "The quick brown fox jumps over the lazy dog.",
        "Python is a powerful and versatile programming language.",
        "Practice makes perfect, so keep practicing your typing skills."
    ]

    # Choose a random text from the list
    text = random.choice(texts)

    # Run the typing test
    wpm, accuracy = typing_test(text)

    # Display the results
    print("\n--- Results ---")
    print(f"Typing Speed: {wpm:.2f} words per minute")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    main()