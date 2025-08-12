board = [" " for _ in range(9)]  

def print_board():
    print(board[0], "|", board[1], "|", board[2])
    print("-" * 9)
    print(board[3], "|", board[4], "|", board[5])
    print("-" * 9)
    print(board[6], "|", board[7], "|", board[8])

def check_win(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  
        [0,3,6], [1,4,7], [2,5,8],  
        [0,4,8], [2,4,6]            
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def tic_tac_toe():
    current_player = "X"
    for _ in range(9):
        print_board()
        move = input(f"Player {current_player}, choose position (1-9): ")
        if not move.isdigit() or int(move) < 1 or int(move) > 9:
            print("Invalid input. Try again.")
            continue
        move = int(move) - 1
        if board[move] != " ":
            print("Spot taken. Try again.")
            continue
        board[move] = current_player
        if check_win(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            return
        current_player = "O" if current_player == "X" else "X"
    print_board()
    print("It's a tie!")

if __name__ == "__main__":
    tic_tac_toe()
