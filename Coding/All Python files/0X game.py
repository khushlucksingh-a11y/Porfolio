print("Tic Tac Toe Game")
board = ['1','2','3','4','5','6','7','8','9']
print("WELCOME TO TIC TAC TOE!")
print('\n'+board[0]+' | '+board[1]+' | '+board[2]+'\n--+---+--\n'+board[3]+' | '+board[4]+' | '+board[5]+'\n--+---+--\n'+board[6]+' | '+board[7]+' | '+board[8]+'\n')
turn = 'X'
for _ in range(9):
    move = input(f"Player {turn},choose (1-9): ")
    if move not in board:
        print("Invalid Input Try Again")
        continue
    board[int(move)-1] = turn
    print('\n'+board[0]+' | '+board[1]+' | '+board[2]+'\n--+---+--\n'+board[3]+' | '+board[4]+' | '+board[5]+'\n--+---+--\n'+board[6]+' | '+board[7]+' | '+board[8]+'\n')
    w = [(0,1,2),(0,3,6),(6,7,8),(2,5,8),(1,4,7),(2,4,6),(0,4,8),(3,4,5)]
    if any(board[a]==board[b]==board[c]==turn for a,b,c in w):
        print(f"🎉🥳 Player {turn} wins!"); break
    turn = 'O' if turn == "X" else 'X' 
else:
    print("It's a draw!")