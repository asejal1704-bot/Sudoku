import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "sudoku_master.db"


def get_connection():
    """Open a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the game history table if it does not exist."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS game_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                score INTEGER NOT NULL,
                elapsed_seconds INTEGER NOT NULL,
                mistakes INTEGER NOT NULL,
                hints INTEGER NOT NULL,
                completed_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()


def save_game(player_name, difficulty, score, elapsed, mistakes, hints):
    """Save one completed game."""
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO game_history
            (player_name, difficulty, score, elapsed_seconds, mistakes, hints)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (player_name, difficulty, score, elapsed, mistakes, hints))
        connection.commit()


def get_history(player_name=None):
    """Return saved games, optionally filtered by player."""
    with get_connection() as connection:
        if player_name:
            rows = connection.execute("""
                SELECT id, player_name, difficulty, score, elapsed_seconds,
                       mistakes, hints, completed_at
                FROM game_history
                WHERE player_name = ?
                ORDER BY id DESC
            """, (player_name,)).fetchall()
        else:
            rows = connection.execute("""
                SELECT id, player_name, difficulty, score, elapsed_seconds,
                       mistakes, hints, completed_at
                FROM game_history
                ORDER BY id DESC
            """).fetchall()

    columns = [
        "id", "player_name", "difficulty", "score", "elapsed_seconds",
        "mistakes", "hints", "completed_at"
    ]
    return columns, rows