def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board):
    print("\n")
    for i, row in enumerate(board):
        print("  " + " | ".join(row))
        if i < 2:
            print("  ---------")
    print("\n")


def check_winner(board, player):
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))


def get_move(board, player):
    while True:
        try:
            move = input(f"  Player {player}, enter row and column (e.g. 1 2): ")
            row, col = map(int, move.split())
            if row < 1 or row > 3 or col < 1 or col > 3:
                print("  ⚠️  Please enter numbers between 1 and 3.")
            elif board[row - 1][col - 1] != " ":
                print("  ⚠️  That spot is already taken!")
            else:
                return row - 1, col - 1
        except ValueError:
            print("  ⚠️  Invalid input. Enter two numbers like: 1 2")


def play_game():
    print("=" * 30)
    print("      🎮 TIC TAC TOE")
    print("=" * 30)
    print("  Rows and columns are numbered 1-3.")
    print("  Example: '2 3' = row 2, column 3\n")

    board = create_board()
    players = ["X", "O"]
    turn = 0

    while True:
        player = players[turn % 2]
        print_board(board)
        row, col = get_move(board, player)
        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print(f"  🎉 Player {player} wins! Congratulations!\n")
            break

        if is_board_full(board):
            print_board(board)
            print("  🤝 It's a draw!\n")
            break

        turn += 1

    again = input("  Play again? (y/n): ").strip().lower()
    if again == "y":
        play_game()
    else:
        print("\n  Thanks for playing! 👋\n")


if __name__ == "__main__":
    play_game()
