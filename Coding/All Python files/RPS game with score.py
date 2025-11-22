input("Enter the level for the questions: 1. Easy 2. Medium 3. Hard 4. Hardest (note enter the number adjoining the level)")
print("True/False Game")
print("Some Gemeral Knowledge Questions")
score = 0 #set score to 0 at the start o the game
question = input("1. The Great Wall of China is visible from the Moon. ")
if question == 'false':
    print("Correct answer!")
    score = score + 1 #increment in score
else:
    print("Incorrect answer. correct answer is false")
question = input("The capital of Australia is Sydney. ")
if question == 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer. correct answer is false")
question = input("Water boils at 100°C at sea level.")
if question == 'true':
    print("Correct answer!")
    score = score + 1 #increment in score
else:
    print("Incorrect answer. correct answer is true")
question = input("There are 365 days in a leap year.")
if question == 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer. correct answer is false")
question = input("The human body has four lungs.")
if question == 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer. correct answer is false")
print("Some Science Questions")
question = input("The chemical symbol for gold is Au.")
if question == 'true':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer. correct answer is true")
question= input("Humans have more than two senses.")
if question== 'true':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer Correct answer is true")
print("Some Technology Questions")
question= input("JavaScript is the same as Java.")
if question== 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer correct answer is false")
question = input("HTML is used for creating the structure of web pages.")
if question== 'true':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer Correct answer is true")
question = input("The first computer virus was created in the 2000s.")
if question== 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer Correct answer is false")
question= input("A kilobyte is larger than a megabyte.")
if question== 'false':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer Correct answer is false")
question= input("AI stands for Artificial Intelligence.")
if question == 'true':
    print("Correct answer!")
    score = score + 1 #increment in score 
else:
    print("Incorrect answer Correct answer is true")

# Display final score
print(f"Your final score is: {score}")
