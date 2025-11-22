import random
import time
import sys

def rock_paper_scissors():
    options = ["rock", "paper", "scissors"]
    user_choice = input("Enter rock, paper, or scissors: ").lower()
    if user_choice not in options:
        print("Invalid choice. Please try again.")
        return
    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("You lose!")

def tic_tac_toe():
    def print_board(board):
        print()
        for i in range(3):
            print(" | ".join(board[i]))
            if i < 2:
                print("--+---+--")
        print()

    def check_win(board, player):
        for i in range(3):
            if all([cell == player for cell in board[i]]):
                return True
            if all([board[j][i] == player for j in range(3)]):
                return True
        if all([board[i][i] == player for i in range(3)]) or \
           all([board[i][2 - i] == player for i in range(3)]):
            return True
        return False

    def get_available_moves(board):
        return [(i, j) for i in range(3) for j in range(3) if board[i][j].isdigit()]

    def player_move(board):
        while True:
            try:
                move = int(input("Enter your move (1-9): ")) - 1
                if move < 0 or move > 8:
                    print("Invalid input. Try again.")
                    continue
                i, j = divmod(move, 3)
                if board[i][j].isdigit():
                    board[i][j] = 'X'
                    break
                else:
                    print("Cell already taken. Try another.")
            except ValueError:
                print("Invalid input. Enter a number between 1 and 9.")

    def computer_move(board):
        print("Computer's move:")
        for i, j in get_available_moves(board):
            board[i][j] = 'O'
            if check_win(board, 'O'):
                return
            board[i][j] = str(i * 3 + j + 1)
        for i, j in get_available_moves(board):
            board[i][j] = 'X'
            if check_win(board, 'X'):
                board[i][j] = 'O'
                return
            board[i][j] = str(i * 3 + j + 1)
        i, j = random.choice(get_available_moves(board))
        board[i][j] = 'O'

    def is_draw(board):
        return all([not cell.isdigit() for row in board for cell in row])

    def play_round():
        board = [[str(i * 3 + j + 1) for j in range(3)] for i in range(3)]
        print_board(board)

        while True:
            player_move(board)
            print_board(board)
            if check_win(board, 'X'):
                print("You win this round!")
                return 'Player'
            if is_draw(board):
                print("This round is a draw!")
                return 'Draw'

            computer_move(board)
            print_board(board)
            if check_win(board, 'O'):
                print("Computer wins this round!")
                return 'Computer'
            if is_draw(board):
                print("This round is a draw!")
                return 'Draw'

    scores = {'Player': 0, 'Computer': 0, 'Draw': 0}
    print("Welcome to Tic Tac Toe with Score!")
    while True:
        result = play_round()
        scores[result] += 1
        print("\nScoreboard:")
        print(f"You: {scores['Player']} | Computer: {scores['Computer']} | Draws: {scores['Draw']}")
        again = input("\nDo you want to play another round? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break

def quiz_game():
    score = 0
    print("Welcome to the Quiz Game!")
    print("You will be asked 5 questions on easy difficulty.")
    time.sleep(1)

    def ask(question, correct_answer):
        nonlocal score
        answer = input(question + "\n> ")
        print("Checking answer...")
        for i in range(31):
            bar = '█' * i + '-' * (30 - i)
            percent = int((i / 30) * 100)
            sys.stdout.write(f'\r[{bar}] {percent}%')
            sys.stdout.flush()
            time.sleep(0.02)
        print()
        if answer.strip().lower() == correct_answer:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    ask("1. The First World War began in the year _________.", "1914")
    ask("2. Mahatma Gandhi launched the _________ Movement in 1930.", "civil disobedience")
    ask("3. The _________ Revolution of 1789 overthrew the French monarchy.", "french")
    ask("4. The Treaty of _________ officially ended World War I.", "versailles")
    ask("5. Adolf Hitler was the leader of the _________ Party in Germany.", "nazi")
    
    print(f"\nYour final score is {score} out of 5.")
    print("Thank you for playing!")

def truth_or_dare():
    truths = [
        "What's a secret you've never told anyone?",
        "Who was your first crush?",
        "Have you ever lied to get out of trouble?",
        "What's the most embarrassing thing you've ever done?",
        "If you could switch lives with someone for a day, who would it be?"
    ]
    
    dares = [
        "Do 10 jumping jacks.",
        "Sing your favorite song out loud.",
        "Do your best celebrity impression.",
        "Act like a chicken for 30 seconds.",
        "Dance without music for 30 seconds."
    ]
    
    print("Welcome to Truth or Dare!")
    
    while True:
        choice = input("Type 'truth' or 'dare' (or 'exit' to go back to main menu): ").lower()
        if choice == "truth":
            print("\nTruth:", random.choice(truths))
        elif choice == "dare":
            print("\nDare:", random.choice(dares))
        elif choice == "exit":
            print("Returning to main menu...\n")
            break
        else:
            print("Invalid choice. Please type 'truth', 'dare', or 'exit'.")

# Main Menu
while True:
    print("Welcome to the combination of many games in one!")
    print("This program will allow you to play a variety of games.")
    print("Please select a game to play:")
    print("1. Rock, Paper, Scissors")
    print("2. Tic Tac Toe")
    print("3. Quiz Game")
    print("4. Truth or Dare")
    print("5. Exit")

    choice = input("Enter the number of your choice: ")

    if choice == "1":
        rock_paper_scissors()
    elif choice == "2":
        tic_tac_toe()
    elif choice == "3":
        quiz_game()
    elif choice == "4":
        truth_or_dare()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid input. Please choose between 1 and 5.")
