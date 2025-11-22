print("True/False Game")
score = 0 #Set score to 0 at the start of the game
question =  input("What is the shortcut for copying folder, file, text, image, etc?")
if question == "Ctrl + C":
    print("Correct answer!")
    score = score + 1
else: 
    print("Incorrect answer, Correct answer is Ctrl + C")
question =  input("What is the shortcut for cutting folder, file, text, image, etc?")
if question == "Ctrl + X":
    print("Correct answer!")
    score = score + 1
else: 
    print("Incorrect answer, Correct answer is Ctrl + X")
print(score)