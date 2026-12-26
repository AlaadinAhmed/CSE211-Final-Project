# Name: Aladdin Ahmed Ali
# ID: 120250045

import random
def create_board():
    # Build a fresh 3x3 board filled with spaces
    board = []
    for i in range(3):
        row = []
        for j in range(3):
            row.append(' ')
        board.append(row)
    return board


def display_board(board):
    # Clear the terminal so the board updates in place
    print("\033[H\033[J", end="")
    print("\t", end="")
    for i in range(3):
        print(f"{i + 1:^6}", end="")
    print()

    for i, row in enumerate(board):
        print(f"{i+1:^5}", end="")
        print("\t", end="")
        for j, cell in enumerate(row):
            print(f"{cell:^5}", end="")

            if j % 3 < 2:
                print("|", end="")
            else:
                print()
                # Only draw dividers between rows, not after the bottom row
                if i < 2:
                    print("\t-----+-----+-----")


def make_move(board, move, turn):
    # Convert 1-based user input to 0-based list indices
    row, column = move
    row -= 1
    column -= 1
    if board[row][column] == " " and turn:
        board[row][column] = "X"
    elif board[row][column] == " " and not turn:
        board[row][column] = "O"
    else:
        print("The cell is already taken.")
    return board


def check_winning(board, turn):
    # Check each row
    for _, row in enumerate(board):
        if all(cell == turn for cell in row):
            return True

    # Check each column
    for col in range(3):
        if all(row[col] == turn for _, row in enumerate(board)):
            return True

    # Check top-left to bottom-right diagonal
    if all(row[i] == turn for i, row in enumerate(board)):
        return True

    # Check top-right to bottom-left diagonal
    if all(row[2 - i] == turn for i, row in enumerate(board)):
        return True

    return False


def find_winning_move(board, mark):
    # Try every open spot on a copy of the board to see if it wins
    for r, row in enumerate(board):
        for c, cell in enumerate(row):
            if cell == " ":
                board_copy = [current_row[:] for current_row in board]
                board_copy[r][c] = mark
                if check_winning(board_copy, mark):
                    return r, c
    return None


def cpu_move(board):
    # Go for the win if O has one
    win_move = find_winning_move(board, "O")
    if win_move is not None:
        r, c = win_move
        board[r][c] = "O"
        return board

    # Otherwise block X from winning next turn
    block_move = find_winning_move(board, "X")
    if block_move is not None:
        r, c = block_move
        board[r][c] = "O"
        return board

    # Grab the center if it's open
    if board[1][1] == " ":
        board[1][1] = "O"
        return board

    # Pick a free corner at random
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    empty_corners = [(r, c) for r, c in corners if board[r][c] == " "]
    if empty_corners:
        r, c = random.choice(empty_corners)
        board[r][c] = "O"
        return board

    # Fall back to any open spot left
    empty_cells = [
        (r, c) for r, row in enumerate(board) for c, cell in enumerate(row) if cell == " "
    ]
    if empty_cells:
        r, c = random.choice(empty_cells)
        board[r][c] = "O"

    return board


def main():
    wins = 0
    losses = 0
    draws = 0
    mode_run = True
    game_on = True
    mode = 0
    turn = True

    # Ask the player which mode they want
    while mode_run:
        try:
            mode = int(input("Select Mode: \n1. Player vs. Player\n2. Player vs. Computer\nChoice: "))
            if mode not in (1, 2):
                print("Please Choose 1 or 2")
        except ValueError:
            print("Please Choose 1 or 2")
        else:
            mode_run = False

    if mode == 1:
        board = create_board()
        while game_on:
            move = ()
            display_board(board)
            incorrect_input = True
            while incorrect_input:
                try:
                    move = tuple(map(int, input("Your move (row column): ").split()))
                    i1, i2 = move
                    if not 1 <= i1 <= 3 and not 1 <= i2 <= 3:
                        print("Please enter two whole numbers between 1 and 3.")
                except ValueError:
                    print("Please enter two numbers.")
                else:
                    incorrect_input = False
            board = make_move(board, move, turn)
            turn_char = " "
            if turn:
                turn_char = "X"
            else:
                turn_char = "O"
            if check_winning(board, turn_char):
                if turn:
                    wins += 1
                else:
                    losses += 1
                print("You win this round!")
                print(format(" Scoreboard ", "-^10"))
                print(f"Wins: {wins}\tLosses: {losses}\tDraws: {draws}\n")
                play_again = True
                while play_again:
                    play = input("Play Again? (y/n): ")
                    if play == 'n':
                        game_on = False
                        play_again = False
                    elif play == 'y':
                        board = create_board()
                        game_on = True
                        play_again = False
                    else:
                        play_again = True
            turn = not turn

    elif mode == 2:
        board = create_board()
        while game_on:
            display_board(board)

            if turn:
                # Human turn (X)
                move = ()
                incorrect_input = True
                while incorrect_input:
                    try:
                        move = tuple(map(int, input("Your move (row column): ").split()))
                        if len(move) != 2:
                            print("Please enter two numbers.")
                            continue
                        i1, i2 = move
                        if not (1 <= i1 <= 3 and 1 <= i2 <= 3):
                            print("Please enter two whole numbers between 1 and 3.")
                        elif board[i1 - 1][i2 - 1] != " ":
                            print("The cell is already taken.")
                        else:
                            incorrect_input = False
                    except ValueError:
                        print("Please enter two numbers.")
                board = make_move(board, move, True)
                turn_char = "X"
            else:
                # CPU turn (O)
                board = cpu_move(board)
                turn_char = "O"

            # Check if someone won or if the board is full
            round_over = False
            if check_winning(board, turn_char):
                display_board(board)
                if turn:
                    wins += 1
                    print("You win this round!")
                else:
                    losses += 1
                    print("Computer wins this round!")
                round_over = True
            elif all(cell != " " for row in board for cell in row):
                display_board(board)
                draws += 1
                print("It's a draw!")
                round_over = True

            # Show scoreboard and ask for another round
            if round_over:
                print(format(" Scoreboard ", "-^25"))
                print(f"Wins: {wins}\tLosses: {losses}\tDraws: {draws}\n")
                play_again = True
                while play_again:
                    play = input("Play Again? (y/n): ").lower()
                    if play == 'n':
                        game_on = False
                        play_again = False
                    elif play == 'y':
                        board = create_board()
                        turn = True
                        play_again = False
                    else:
                        print("Please enter 'y' or 'n'.")
                continue

            turn = not turn


main()
