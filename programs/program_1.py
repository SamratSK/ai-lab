WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def wins(board, mark):
    return any(all(board[i] == mark for i in line) for line in WIN_LINES)


def show(board):
    for start in (0, 3, 6):
        print(" ".join(board[start:start + 3]))


def computer_move(board):
    free = [i for i in (4, 0, 2, 6, 8, 1, 3, 5, 7) if board[i].isdigit()]
    for mark in ("O", "X"):
        for i in free:
            trial = board.copy()
            trial[i] = mark
            if wins(trial, mark):
                return i
    return free[0]


def play():
    board = list("123456789")
    for turn in range(9):
        mark = "X" if turn % 2 == 0 else "O"
        show(board)
        if mark == "X":
            move = input("X, choose an open square: ").strip()
            while move not in set(board).intersection("123456789"):
                move = input("Choose an open square: ").strip()
            square = int(move) - 1
        else:
            square = computer_move(board)
            print(f"O chooses {square + 1}.")
        board[square] = mark

        if wins(board, mark):
            show(board)
            print(f"{mark} wins.")
            return
    show(board)
    print("Draw.")


if __name__ == "__main__":
    play()
