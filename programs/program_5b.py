from itertools import combinations


def conflicts(board):
    return sum(
        board[a] == board[b] or abs(board[a] - board[b]) == b - a
        for a, b in combinations(range(len(board)), 2)
    )


def neighbors(board):
    for col, current in enumerate(board):
        for row in range(len(board)):
            if row != current:
                yield board[:col] + (row,) + board[col + 1:]


def climb(board):
    while True:
        score = conflicts(board)
        print(f"{board} -> {score} conflicts")
        if score == 0:
            return board
        candidate = min(neighbors(board), key=conflicts)
        if conflicts(candidate) >= score:
            return board
        board = candidate


result = climb((1, 3, 1, 2))
print("Solved." if conflicts(result) == 0 else "Local minimum.")
