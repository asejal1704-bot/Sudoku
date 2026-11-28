def calculate_score(difficulty, elapsed_seconds, mistakes, hints):
    """Calculate a simple score using time, mistakes and hints."""
    base_scores = {
        "Easy": 500,
        "Medium": 800,
        "Hard": 1200
    }

    # Faster completion earns a small time bonus.
    time_bonus = max(0, 300 - int(elapsed_seconds // 10))
    mistake_penalty = mistakes * 25
    hint_penalty = hints * 40

    final_score = base_scores.get(difficulty, 500) + time_bonus - mistake_penalty - hint_penalty
    return max(0, final_score)