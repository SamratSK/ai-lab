from itertools import combinations
from math import exp
from random import Random


def conflicts(board):
    return sum(
        abs(board[a] - board[b]) == b - a
        for a, b in combinations(range(len(board)), 2)
    )


def anneal(size=8, seed=7, steps=20_000):
    rng = Random(seed)
    board = rng.sample(range(size), size)
    score = conflicts(board)
    best, best_score = board, score
    for step in range(steps):
        if best_score == 0:
            break
        temperature = max(0.01, 3 * 0.998 ** step)
        a, b = rng.sample(range(size), 2)
        candidate = board.copy()
        candidate[a], candidate[b] = candidate[b], candidate[a]
        new_score = conflicts(candidate)
        delta = new_score - score
        if delta <= 0 or rng.random() < exp(-delta / temperature):
            board, score = candidate, new_score
            if score < best_score:
                best, best_score = board, score
    return best, best_score


board, score = anneal()
print("Rows by column:", board)
print("Attacking pairs:", score)
for row in range(len(board)):
    print(" ".join("Q" if r == row else "." for r in board))
