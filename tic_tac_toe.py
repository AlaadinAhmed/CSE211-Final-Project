def create_board():
    x_board = 0x0000
    # 14 - 15 (Game status): 0 Active. 1 x won. 2 o won 3 = draw
    # 10 - 13 (Move count): 0 to 9
    # 9 (Current Turn): 0 x, 1 o
    # 0 - 9 (Bit mask)
    o_board = 0x0000
    return o_board, x_board

def display_board(board):
    x_board, o_board = board

    # Column headers
    print("\t", end="")
    for i in range(3):
        print(f"{i + 1:^6}", end="")
    print()

    # Board rows
    for i in range(9):
        if i % 3 == 0:
            print(f"{i:^5}", end="")  
            print("\t", end="")  

        if x_board & (1 << i):
            cell = "X"
        elif o_board & (1 << i):
            cell = "O"
        else:
            cell = " "

        print(f"{cell:^5}", end="")

        if i % 3 < 2:
            print("|", end="")   
        else:
            print()             
            if i < 6:
                print("\t-----+-----+-----")





try:
    mode = int(input("Select Mode: \n1. Player vs. Player\n2. Player vs. Computer\nChoice: "))
    if mode != 1 or mode != 2:
        print ("Please Choose 1 or 2")
except ValueError:
    print ("Please Choose 1 or 2")
board = create_board()
display_board(board)

