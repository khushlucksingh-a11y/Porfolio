print("true false game")
# Dictionary with questions, answers, and explanations
questions = {
    "The capital of France is Berlin.": False,
    "The sun is a star.": True,
    "The largest planet in our solar system is Earth.": False,
    "Python is a programming language.": True,
    "The highest mountain in the world is Mount Everest.": True,
}
# Initialize score
score = 0
# Iterate over questions
for question, answer in questions.items():
    # Ask the question
    user_answer = input(question + " (True/False): ")
    # Convert user answer to boolean
    if user_answer.lower() == "true":
        user_answer = True
    elif user_answer.lower() == "false":
        user_answer = False
    else:
        print("Invalid input. Please enter 'True' or 'False'.")
        continue
    # Check if user answer is correct
    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The correct answer is {answer}.")
# Display final score
print(f"\nGame over! Your final score is {score} out of {len(questions)}.")
