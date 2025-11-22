print("Quiz")
score = 0 # Initialize score is 0 at the stat of the game
question= int(input("number 1 = 5 and number 2 = 10 and number 3 = 2, then what is their sum"))
if(question==17):
    print("correct answer")
    score= score + 1
else:
    print("Incorrect answer")

question= int(input("number 1 = 5 and number 2 = 10 and number 3 = 2, then what is their multiprication"))
if(question==100):
    print("correct answer")
    score= score + 1
else:
    print("Incorrect answer")

print(score)