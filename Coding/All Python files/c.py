print("Truth or lie Game")

score = 0  # Initialize score to 0 at the start of the game

question = int(input("Year in which first IndoPak war was fought: "))

if (question == 1971):
    print('You won')
    score = score + 1  # Increment score if the answer is correct
else:
    print("You lost")

question = int(input("Britain occupied Scotland in which year: "))

if (question == 1707):
    print("You Won")
    score = score + 1  # Increment score if the answer is correct
else:
    print("You lost")

question = int(input("Pakistan and India got partitioned in this year before independence: "))

if (question == 1942):  # Corrected the expected answer to 1942
    print('You Won')
    score = score + 1  # Increment score if the answer is correct
else:
    print("You lost")

print("Your final score is:", score)  # Display the final score at the end of the game
