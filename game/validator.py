def is_valid_move(board, row, col, number):
    """Check whether number can be placed at board[row][col]."""

    if number == 0:
        return True

    # Check the complete row.
    for c in range(9):
        if c != col and board[row][c] == number:
            return False

    # Check the complete column.
    for r in range(9):
        if r != row and board[r][col] == number:
            return False

    # Find the top-left corner of the current 3x3 box.
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if (r, c) != (row, col) and board[r][c] == number:
                return False

    return True


def find_conflicts(board):
    """Return a set containing cells that break Sudoku rules."""

    conflicts = set()

    for row in range(9):
        for col in range(9):
            number = board[row][col]

            if number == 0:
                continue

            if not is_valid_move(board, row, col, number):
                conflicts.add((row, col))

    return conflicts


def is_complete_and_valid(board):
    """A board is complete when it has no blanks or conflicts."""

    for row in board:
        if 0 in row:
            return False

    return len(find_conflicts(board)) == 0
