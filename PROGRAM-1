
board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")

def check_win(p):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]

    return any(all(board[i] == p for i in w)
               for w in wins)

player = "X"

for turn in range(9):
    display()

    while True:
        pos = int(input(f"Player {player}, enter position (1-9): ")) - 1

        if 0 <= pos < 9 and board[pos] == " ":
            break

        print("Invalid move! Try again.")

    board[pos] = player

    if check_win(player):
        display()
        print("Player", player, "wins!")
        break

    player = "O" if player == "X" else "X"

else:
    display()
    print("Game Draw!")
