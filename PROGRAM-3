import heapq

def heuristic(state, goal):
    return sum(s != g and s != 0
               for s, g in zip(state, goal))

def neighbours(state):
    pos = state.index(0)
    row, col = divmod(pos, 3)
    result = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            p = r * 3 + c
            new[pos], new[p] = new[p], new[pos]
            result.append(tuple(new))

    return result

def astar(start, goal):
    queue = [(heuristic(start, goal), 0, start, [start])]
    visited = set()

    while queue:
        f, g, state, path = heapq.heappop(queue)

        if state == goal:
            return path

        if state in visited:
            continue

        visited.add(state)

        for new in neighbours(state):
            if new not in visited:
                cost = g + 1
                f = cost + heuristic(new, goal)
                heapq.heappush(queue,
                               (f, cost, new, path + [new]))

    return None

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

solution = astar(start, goal)

if solution:
    print("Solution Found!")
    for state in solution:
        for i in range(0, 9, 3):
            print(*state[i:i+3])
        print()

    print("Total Moves:", len(solution) - 1)
else:
    print("No solution found")
