import random
from game.solver import generate_solution, count_solutions


DIFFICULTY_BLANKS = {
    "Easy": 36,
    "Medium": 44,
    "Hard": 50
}


def generate_puzzle(difficulty="Easy"):
    """Generate a puzzle with one unique solution."""

    solution = generate_solution()
    puzzle = [row.copy() for row in solution]

    target_blanks = DIFFICULTY_BLANKS.get(difficulty, 36)
    positions = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(positions)

    removed = 0

    for row, col in positions:
        if removed >= target_blanks:
            break

        previous = puzzle[row][col]
        puzzle[row][col] = 0

        # Keep the removal only if exactly one solution remains.
        test_board = [line.copy() for line in puzzle]

        if count_solutions(test_board, limit=2) == 1:
            removed += 1
        else:
            puzzle[row][col] = previous

    return puzzle, solution
