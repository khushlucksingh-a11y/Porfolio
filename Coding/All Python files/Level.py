import time
import os
import sys
import random
#Quiz with Score Tracking
print("Welcome to the Quiz Game!")
sleep_time = 1  # Set sleep time to 1 second
time.sleep(sleep_time)
print("here are some rules to follow")
sleep_time = 1  # Set sleep time to 1 second
time.sleep(sleep_time)
print("1. Answer the questions with 'true' or 'false'.")
sleep_time = 1  # Set sleep time to 1 second
time.sleep(sleep_time)
print("2. Each correct answer earns you 1 point.")
sleep_time = 1  # Set sleep time to 1 second
time.sleep(sleep_time)
print("3. The game ends when you answer all questions.")
sleep_time = 1  # Set sleep time to 1 second
time.sleep(sleep_time)
print("! Easy Level !")
print("2 Medium Level !")
print("3 Hard Level !")
print("4 Hardest Level !")
level = input("Enter the level for the questions:  ")
score = 0  # Set score to 0 at the start of the game
if level == '1':
    print("True/False Game - Easy Level")
    print("Some General Knowledge Questions")
    questions = [
        ("The Great Wall of China is visible from the Moon.", 'false'),
        ("The capital of Australia is Sydney.", 'false'),
        ("Water boils at 100°C at sea level.", 'true'),
        ("There are 365 days in a leap year.", 'false'),
        ("The human body has four lungs.", 'false')
    ]
    for question, answer in questions:
        user_answer = input(f"{question} (true/false): ").strip().lower()
        if user_answer == answer:
            print("Correct answer!")
            score += 1  # Increment score
        else:
            print(f"Incorrect answer. Correct answer is {answer}")
    print(f"Your score: {score} out of {len(questions)}")
elif level == '2':
    print("True/False Game - Medium Level")
    print("Some Science Questions")
    questions = [
        ("The chemical symbol for gold is Au.", 'true'),
        ("Humans have more than two senses.", 'true')
    ]
    for question, answer in questions:
        user_answer = input(f"{question} (true/false): ").strip().lower()
        if user_answer == answer:
            print("Correct answer!")
            score += 1
        else:
            print(f"Incorrect answer. Correct answer is {answer}")
    print(f"Your score: {score} out of {len(questions)}")
elif level == '3':
    print("True/False Game - Hard Level")
    print("Some History Questions")
    questions = [
        ("The Titanic was the first ship to use sonar.", 'false'),
        ("Cleopatra was the last active ruler of the Ptolemaic Kingdom of Egypt.", 'true')
    ]
    for question, answer in questions:
        user_answer = input(f"{question} (true/false): ").strip().lower()
        if user_answer == answer:
            print("Correct answer!")
            score += 1
        else:
            print(f"Incorrect answer. Correct answer is {answer}")
    print(f"Your score: {score} out of {len(questions)}")
elif level == '4':
    print("True/False Game - Hardest Level")
    print("Some Technology Questions")
    questions = [
        ("JavaScript is the same as Java.", 'false'),
        ("HTML is used for creating the structure of web pages.", 'true')
    ]
    for question, answer in questions:
        user_answer = input(f"{question} (true/false): ").strip().lower()
        if user_answer == answer:
            print("Correct answer!")
            score += 1
        else:
            print(f"Incorrect answer. Correct answer is {answer}")
    print(f"Your score: {score} out of {len(questions)}")
print("Thank you for playing the Quiz Game!")
# End of the quiz game
# Note: The code above is a complete quiz game with score tracking based on the user's level choice.
# The code above is a complete quiz game with score tracking based on the user's level choice.
# The game includes questions from different categories based on the selected level.

