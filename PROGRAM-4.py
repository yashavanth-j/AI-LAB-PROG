import random

N = 8

def heuristic(board):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or \
               abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts

def hill_climbing():
    board = [random.randrange(N) for _ in range(N)]

    while True:
        current = heuristic(board)

        if current == 0:
            return board

        best = board[:]
        best_cost = current

        for col in range(N):
            for row in range(N):
                neighbour = board[:]
                neighbour[col] = row
                cost = heuristic(neighbour)

                if cost < best_cost:
                    best = neighbour
                    best_cost = cost

        if best_cost >= current:
            board = [random.randrange(N) for _ in range(N)]
        else:
            board = best

def display(board):
    for row in range(N):
        for col in range(N):
            print("Q" if board[col] == row else ".", end=" ")
        print()

solution = hill_climbing()

print("Solution Found:")
display(solution)
print("Number of Conflicts:", heuristic(solution))
