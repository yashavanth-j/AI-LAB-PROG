import math

def alpha_beta(depth, index, maximizing, values, alpha, beta):

    if depth == 3:
        return values[index]

    if maximizing:
        best = -math.inf

        for i in range(2):
            val = alpha_beta(depth + 1, index * 2 + i,
                             False, values, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Branch pruned at depth:", depth)
                break

        return best

    else:
        best = math.inf

        for i in range(2):
            val = alpha_beta(depth + 1, index * 2 + i,
                             True, values, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                print("Branch pruned at depth:", depth)
                break

        return best

values = [3, 5, 6, 9, 1, 2, 0, -1]

print("Leaf Node Values:", values)

result = alpha_beta(0, 0, True, values,
                    -math.inf, math.inf)

print("Optimal Value:", result)
