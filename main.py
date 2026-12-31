'''
1. show the board
2. ask the user to place symbol, use clicks Enter
3. updated board shows up
4. requests input from player 2, user enters
5. updates the board
6. something running in background needs to tell if theres
a win loss or draw they need to display message and end game

'''    
board = [[" "," "," "],[" "," "," "],[" "," "," "]]
turn = "X"
winner = None

# Prints the given board with all the pipes and dashes, including whatever X's and O's are in it
def show_board(board):
    for row_num in range(3):
        row = board[row_num]
        row_text = ""
        for index in range(3):
            if index < 2:
                row_text = row_text + row[index] + "|"
            else:
                row_text = row_text + row[index]
        print(row_text)
        if row_num < 2: 
            print("-----")

# 
def update_board(symbol):
    row_num = input("Enter row number (1-3): ")
    col_num = input("Enter column number (1-3): ")
    board[int(row_num) - 1][int(col_num) - 1] = symbol
    show_board(board)

def has_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return True
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return True

    return (
        board[0][0] == board[1][1] == board[2][2] != " "
        or board[0][2] == board[1][1] == board[2][0] != " "
    )


show_board(board)

#square = board[int(row_num) - 1][int(col_num) - 1]
while any(" " in row for row in board):
    update_board(turn)
    if has_winner(board):
        print(f"{turn} won!")
        winner = turn
        break
    if turn == "X":
        turn = "O"
    else:
        turn = "X"

if winner is None:
    print("It's a draw!")

