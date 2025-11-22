#Random Module
import random
choices = ["Rock","Paper","Scissors"]
computer = random. choice(choices)
human = input("Enter Rock/Paper/Scissors")
if computer == "Rock" and human == "Paper":
    print(computer)
    print("You Win")
elif computer == "Paper" and human == "Scissors":
    print(computer)
    print("You Win")
elif computer == "Scissors" and human == "Rock":
    print(computer)
    print("You Win")
elif computer == "Rock" and human == "Scissors":
    print(computer)
    print("You Loose")
elif computer == "Paper" and human == "Rock":
    print(computer)
    print("You Loose")
elif computer == "Scissors" and human == "Paper":
    print(computer)
    print("You Loose")
elif computer == "Rock" and human == "Rock":
    print(computer)
    print('Draw')
elif computer == "Paper" and human == "Paper":
    print(computer)
    print('Draw')
else:
    print(computer)
    print('Draw')