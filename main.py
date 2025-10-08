import random


def display_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def check_winner(board, player):
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]  # diagonals
    ]
    for combo in win_combos:
        if all(board[i] == player for i in combo):
            return True
    return False


def is_full(board):
    return all(space != " " for space in board)


def player_move(board):
    while True:
        try:
            move = int(input("Choose your position (1-9): ")) - 1
            if move < 0 or move > 8:
                print("❌ Invalid position! Choose between 1 and 9.")
            elif board[move] != " ":
                print("⚠️ That spot is already taken!")
            else:
                return move
        except ValueError:
            print("❌ Please enter a valid number (1-9).")


def computer_move(board):
    available_moves = [i for i, spot in enumerate(board) if spot == " "]
    move = random.choice(available_moves)
    print(f"💻 Computer chooses position {move + 1}")
    return move


def tic_tac_toe():
    print("🎮 Welcome to Tic Tac Toe!")
    print("You are X, and the computer is O.")

    while True:
        board = [" "] * 9
        game_on = True
        current_player = "X"

        display_board(board)

        while game_on:
            if current_player == "X":
                move = player_move(board)
            else:
                move = computer_move(board)

            board[move] = current_player
            display_board(board)

            if check_winner(board, current_player):
                if current_player == "X":
                    print("🏆 Congratulations! You win!")
                else:
                    print("💻 Computer wins this round!")
                game_on = False
            elif is_full(board):
                print("🤝 It's a tie!")
                game_on = False
            else:
                current_player = "O" if current_player == "X" else "X"

        replay = input("🔁 Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("👋 Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    tic_tac_toe()
