import random
import math

N = 8

def heuristic(board):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or \
               abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts

def simulated_annealing():
    board = [random.randrange(N) for _ in range(N)]
    temperature = 100
    cooling_rate = 0.995

    while temperature > 0.001:
        current_cost = heuristic(board)

        if current_cost == 0:
            return board

        neighbour = board[:]
        col = random.randrange(N)
        neighbour[col] = random.randrange(N)

        new_cost = heuristic(neighbour)
        delta = new_cost - current_cost

        if delta < 0 or random.random() < \
                math.exp(-delta / temperature):
            board = neighbour

        temperature *= cooling_rate

    return board if heuristic(board) == 0 else None

def display(board):
    for row in range(N):
        for col in range(N):
            print("Q" if board[col] == row else ".", end=" ")
        print()

solution = simulated_annealing()

if solution:
    print("Solution Found!")
    display(solution)
    print("Number of Conflicts:", heuristic(solution))
else:
    print("Solution not found. Try again.")
