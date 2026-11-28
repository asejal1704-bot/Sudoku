import random


def find_empty(board):
    """Find the next empty cell. Return None when the board is full."""

    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col

    return None


def can_place(board, row, col, number):
    """Check row, column and 3x3 box constraints."""

    if number in board[row]:
        return False

    for r in range(9):
        if board[r][col] == number:
            return False

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == number:
                return False

    return True


def solve_board(board):
    """Solve a board using recursive backtracking."""

    empty = find_empty(board)

    if empty is None:
        return True

    row, col = empty

    for number in range(1, 10):
        if can_place(board, row, col, number):
            board[row][col] = number

            if solve_board(board):
                return True

            # Backtrack: undo the number and try another one.
            board[row][col] = 0

    return False


def count_solutions(board, limit=2):
    """Count solutions, stopping early when limit is reached."""

    empty = find_empty(board)

    if empty is None:
        return 1

    row, col = empty
    total = 0

    for number in range(1, 10):
        if can_place(board, row, col, number):
            board[row][col] = number
            total += count_solutions(board, limit)

            board[row][col] = 0

            if total >= limit:
                return total

    return total


def generate_solution():
    """Create a complete valid Sudoku solution with randomized choices."""

    board = [[0 for _ in range(9)] for _ in range(9)]

    def fill():
        empty = find_empty(board)

        if empty is None:
            return True

        row, col = empty
        numbers = list(range(1, 10))
        random.shuffle(numbers)

        for number in numbers:
            if can_place(board, row, col, number):
                board[row][col] = number

                if fill():
                    return True

                board[row][col] = 0

        return False

    fill()
    return board
