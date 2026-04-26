def is_safe(board, row, col):
    for i in range(row):
        # same column or same diagonal
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def print_board(board):
    n = len(board)
    for r in range(n):
        row_str = ""
        for c in range(n):
            if board[r] == c:
                row_str += " Q "
            else:
                row_str += " . "
        print(row_str)
    print()  # blank line after each board


def solve(board, row, n):
    if row == n:
        global solutions
        solutions += 1
        print("Solution Found (as indices):", board)   # e.g. [1, 3, 0, 2]
        print("Board:")
        print_board(board)                             # pretty print board
        return  # don't stop, just return to explore more

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1, n)

            # backtrack
            board[row] = -1


n = 8
solutions = 0
board = [-1] * n
solve(board, 0, n)
print("Total solutions:", solutions)