board = [" "]*9
turn = 0

while " " in board:
    for i in range(3):
        print(board[i*3], "|", board[i*3+1], "|", board[i*3+2])
        if i<2: print("--+---+--")
    move = int(input(f"Player {'X' if turn%2==0 else 'O'} choose (0-8): "))
    if board[move]==" ":
        board[move] = 'X' if turn%2==0 else 'O'
        wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        if any(board[a]==board[b]==board[c]==board[move] for a,b,c in wins):
            for i in range(3):
                print(board[i*3], "|", board[i*3+1], "|", board[i*3+2])
            print(f"Player {'X' if turn%2==0 else 'O'} wins!")
            break
        turn += 1
else:
    for i in range(3):
        print(board[i*3], "|", board[i*3+1], "|", board[i*3+2])
    print("It's a draw!")
