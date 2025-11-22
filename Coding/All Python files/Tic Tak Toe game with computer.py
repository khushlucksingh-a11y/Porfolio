import random

def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("--+---+--")
    print()

def check_win(board, player):
    for i in range(3):
        if all([cell == player for cell in board[i]]):  # row
            return True
        if all([board[j][i] == player for j in range(3)]):  # column
            return True
    if all([board[i][i] == player for i in range(3)]) or all([board[i][2-i] == player for i in range(3)]):  # diagonals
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
    # Try to win
    for i, j in get_available_moves(board):
        board[i][j] = 'O'
        if check_win(board, 'O'):
            return
        board[i][j] = str(i * 3 + j + 1)

    # Try to block player's win
    for i, j in get_available_moves(board):
        board[i][j] = 'X'
        if check_win(board, 'X'):
            board[i][j] = 'O'
            return
        board[i][j] = str(i * 3 + j + 1)

    # Otherwise, random move
    i, j = random.choice(get_available_moves(board))
    board[i][j] = 'O'

def is_draw(board):
    return all([not cell.isdigit() for row in board for cell in row])

def tic_tac_toe():
    board = [[str(i * 3 + j + 1) for j in range(3)] for i in range(3)]
    print("Welcome to Tic Tac Toe!")
    print_board(board)

    while True:
        player_move(board)
        print_board(board)
        if check_win(board, 'X'):
            print("You win!")
            break
        if is_draw(board):
            print("It's a draw!")
            break

        computer_move(board)
        print_board(board)
        if check_win(board, 'O'):
            print("Computer wins!")
            break
        if is_draw(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    tic_tac_toe()
