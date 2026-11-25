from math import inf


def alpha_beta(tree, alpha, beta, maximizing, visited):
    if isinstance(tree, int):
        visited.append(tree)
        return tree

    best = -inf if maximizing else inf
    for child in tree:
        score = alpha_beta(child, alpha, beta, not maximizing, visited)
        if maximizing:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best


tree = (((3, 5), (6, 9)), ((1, 2), (0, -1)))
visited = []
print("Root value:", alpha_beta(tree, -inf, inf, True, visited))
print("Leaves evaluated:", visited)
print("Leaves skipped:", 8 - len(visited))
