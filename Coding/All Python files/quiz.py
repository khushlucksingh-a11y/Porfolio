import time
import sys
import random
import os
score = 0
print("Welcome to the Quiz Game!")
print("Here are the rules:")
print("1. You will be asked a series of questions.")
print("2. You will have 60 seconds to answer each question.")
print("3. You will earn points for each correct answer.")
print("4. The game ends when you answer all questions or run out of time.")
print("5. Type 'exit' to quit the game at any time.")
print("Tell me your name to start the game:")
name = input("Name: ")
print(f"Hello, {name}! tell me the level at which you want to play (easy, medium, hard):\n")
print("1. Easy")
print("2. Medium")
print("3. Hard")
level = input("Level: ")
if level == "1":
    level = "easy"
    print("You have selected Easy level.")
    print("You will be asked 9 questions.")
    print("You have 60 seconds to answer each question.")
    print("You will earn 1 point for each correct answer.")
elif level == "2":
    level = "medium"
    print("You have selected Medium level.")
    print("You will be asked 5 questions.")
    print("You have 45 seconds to answer each question.")
    print("You will earn 1 points for each correct answer.")
elif level == "3":
    level = "hard"
    print("You have selected Hard level.")
    print("You will be asked 5 questions.")
    print("You have 30 seconds to answer each question.")
    print("You will earn 1 points for each correct answer.")
else:
    print("Invalid level selected. Exiting the game.")
    restart = input("Do you want to restart the game? (yes/no): ")
    if restart.lower() == "yes":
        os.system('python quiz.py')
    else:
        print("Goodbye!")
    sys.exit()
# Define the questions and answers
if level == "easy":

    questions = input("What is the Python file extension: ")
    if questions == "py":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'py'.")
        score = 0
    questions = input("What is the Java file extension: ")
    if questions == "java":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'java'.")
        score = 0
    questions = input("What is the C++ file extension: ")
    if questions == "cpp":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'cpp'.")
        score = 0
    questions = input("What is the C# file extension: ")
    if questions == "cs":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'cs'.")
        score = 0
    questions = input("What is the JavaScript file extension: ")
    if questions == "js":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'js'.")
        score = 0
    questions = input("What is the HTML file extension: ")
    if questions == "html":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'html'.")
        score = 0
    questions = input("What is the CSS file extension: ")
    if questions == "css":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'css'.")
        score = 0
    questions = input("What is the PHP file extension: ")
    if questions == "php":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'php'.")
        score = 0
    questions = input("What is the Ruby file extension: ")
    if questions == "rb":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'rb'.")
        score = 0
    print(f"Your score is {score} out of 9.")
    if score >= 5:
        print("Congratulations! You have passed the quiz.")
    else:
        print("Sorry! You have failed the quiz.")
elif level == "medium":
    question = input("Wat is the capital of France? ")
    if question == "Paris":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Paris'.")
        score = 0
    questions = input("What is the capital of Germany? ")
    if questions == "Berlin":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Berlin'.")
        score = 0
    questions = input("What is the capital of Italy? ")
    if questions == "Rome":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Rome'.")
        score = 0
    questions = input("What is the capital of Spain? ")
    if questions == "Madrid":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Madrid'.")
        score = 0
    questions = input("What is the capital of Portugal? ")
    if questions == "Lisbon":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Lisbon'.")
        score = 0
    print(f"Your score is {score} out of 5.")
    if score >= 3:
        print("Congratulations! You have passed the quiz.")
    else:
        print("Sorry! You have failed the quiz.")
        restart = input("Do you want to restart the game? (yes/no): ")
        if restart.lower() == "yes":
            os.system('python quiz.py')
        else:
            print("Goodbye!")
            sys.exit()
elif level == "hard":
    questions = input("What is the capital of USA? ")
    if questions == "Washington":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Washington'.")
        score = 0
    questions = input("What is the capital of Canada? ")
    if questions == "Ottawa":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Ottawa'.")
        score = 0
    questions = input("What is the capital of Mexico? ")
    if questions == "Mexico City":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Mexico City'.")
        score = 0
    questions = input("What is the capital of Brazil? ")
    if questions == "Brasilia":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Brasilia'.")
        score = 0
    questions = input("What is the capital of Argentina? ")
    if questions == "Buenos Aires":
        print("Correct!")
        score = 1
    else:
        print("Incorrect. The correct answer is 'Buenos Aires'.")
        score = 0
    print(f"Your score is {score} out of 5.")
    if score >= 3:
        print("Congratulations! You have passed the quiz.")
    else:
        print("Sorry! You have failed the quiz.")
        restart = input("Do you want to restart the game? (yes/no): ")
        if restart.lower() == "yes":
            os.system('python quiz.py')
        else:
            print("Goodbye!")
            sys.exit()
    print("Thank you for playing the Quiz Game!")
    print("Goodbye!")