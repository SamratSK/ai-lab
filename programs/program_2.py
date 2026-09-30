GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = ((1, 0, "D"), (0, 1, "R"), (-1, 0, "U"), (0, -1, "L"))


def neighbors(board):
    blank = board.index(0)
    row, col = divmod(blank, 3)
    for dr, dc, move in MOVES:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            other = 3 * r + c
            state = list(board)
            state[blank], state[other] = state[other], state[blank]
            yield tuple(state), move


def solve(start, limit):
    stack = [(start, "")]
    best_depth = {}
    while stack:
        board, path = stack.pop()
        depth = len(path)
        if depth >= best_depth.get(board, limit + 1):
            continue
        best_depth[board] = depth
        if board == GOAL:
            return path
        if depth < limit:
            for state, move in reversed(list(neighbors(board))):
                stack.append((state, path + move))
    return None


start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
path = solve(start, limit=12)
print("Start:", start)
print("Goal: ", GOAL)
print("Blank moves:", " ".join(path) if path is not None else "No path")
