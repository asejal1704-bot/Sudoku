def format_time(total_seconds):
    """Convert seconds into MM:SS format."""
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes:02d}:{seconds:02d}"


def copy_board(board):
    """Create a safe copy of a two-dimensional board."""
    return [row.copy() for row in board]