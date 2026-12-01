
class EightPuzzle:

    def __init__(self, initial, goal):
        self.initial = tuple(initial)
        self.goal = tuple(goal)

    def display(self, state):
        for i in range(0, 9, 3):
            for j in range(i, i + 3):
                if state[j] == 0:
                    print("_", end=" ")
                else:
                    print(state[j], end=" ")
            print()
        print()

    def generate_states(self, state):
        neighbours = []
        blank = state.index(0)

        row = blank // 3
        col = blank % 3

        moves = [
            (-1, 0, "UP"),
            (1, 0, "DOWN"),
            (0, -1, "LEFT"),
            (0, 1, "RIGHT")
        ]

        for dr, dc, direction in moves:
            new_row = row + dr
            new_col = col + dc

            if 0 <= new_row < 3 and 0 <= new_col < 3:

                new_position = new_row * 3 + new_col
                new_state = list(state)

                new_state[blank], new_state[new_position] = (
                    new_state[new_position], new_state[blank]
                )

                neighbours.append(
                    (tuple(new_state), direction)
                )

        return neighbours

    def dfs(self, max_depth=30):

        stack = [(self.initial, [], 0)]
        visited = {}
        explored = 0

        while stack:

            state, path, depth = stack.pop()

            if state in visited and visited[state] <= depth:
                continue

            visited[state] = depth
            explored += 1

            if state == self.goal:
                return path, explored

            if depth >= max_depth:
                continue

            neighbours = self.generate_states(state)

            for new_state, direction in neighbours:

                if (new_state not in visited or
                        depth + 1 < visited[new_state]):

                    new_path = path + [
                        (new_state, direction)
                    ]

                    stack.append(
                        (new_state, new_path, depth + 1)
                    )

        return None, explored

    def solve(self):

        print("8 PUZZLE USING DFS")
        print("-------------------")

        print("\nInitial State:")
        self.display(self.initial)

        print("Goal State:")
        self.display(self.goal)

        path, explored = self.dfs(max_depth=2)

        if path is not None:

            print("Goal State Reached Successfully!")
            print("\nSolution Path:")

            print("Step 0: Initial State")
            self.display(self.initial)

            for step, (state, direction) in enumerate(path, 1):

                print("Step", step, ": Move", direction)
                self.display(state)

            print("Total Moves:", len(path))
            print("Total States Explored:", explored)

        else:
            print("No solution found within depth limit.")


# Main Program

initial = [
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
]

goal = [
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
]

puzzle = EightPuzzle(initial, goal)
puzzle.solve()
