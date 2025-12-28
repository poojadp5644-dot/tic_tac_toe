# ================================
# TIC TAC TOE (X - O Game)
# ================================

board = [" " for _ in range(9)]

def display_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_winner(player):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def check_draw():
    return " " not in board

def player_move(player):
    while True:
        try:
            pos = int(input(f"Player {player}, enter position (1-9): ")) - 1
            if pos < 0 or pos > 8:
                print("Enter number between 1 and 9.")
            elif board[pos] != " ":
                print("That position is already taken.")
            else:
                board[pos] = player
                break
        except:
            print("Please enter a valid number.")

def play_game():
    current_player = "X"
    display_board()

    while True:
        player_move(current_player)
        display_board()

        if check_winner(current_player):
            print(f"Player {current_player} wins 🎉")
            break

        if check_draw():
            print("Game is a draw 😐")
            break

        current_player = "O" if current_player == "X" else "X"

while True:
    board = [" " for _ in range(9)]
    play_game()
    
    again = input("Play again? (y/n): ").lower()
    if again != "y":
        print("Thank you for playing 😊")
        break
