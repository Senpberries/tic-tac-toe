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

def update_board(symbol):
    row_num = input("Enter row number (1-3): ")
    col_num = input("Enter column number (1-3): ")
    board[int(row_num) - 1][int(col_num) - 1] = symbol
    show_board(board)


show_board(board)

#square = board[int(row_num) - 1][int(col_num) - 1]
update_board("X")
update_board("O")
update_board("X")
update_board("O")

