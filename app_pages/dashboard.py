import streamlit as st
import pandas as pd
from database.db_manager import get_history


def show_dashboard(player_name):
    st.title("Sudoku Master")
    st.write("Your personal space for logic, focus and puzzle practice.")

    columns, rows = get_history(player_name)
    history = pd.DataFrame(rows, columns=columns)

    total_games = len(history)
    total_score = int(history["score"].sum()) if total_games else 0
    best_score = int(history["score"].max()) if total_games else 0
    average_time = int(history["elapsed_seconds"].mean()) if total_games else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Games completed", total_games)
    c2.metric("Best score", best_score)
    c3.metric("Total points", total_score)

    st.subheader(f"Welcome, {player_name}!")
    st.write("Choose Play Game from the sidebar to start a new Sudoku challenge.")

    if total_games:
        st.info(
            f"Your average completion time is {average_time // 60} min "
            f"{average_time % 60} sec."
        )

        st.subheader("Recent games")
        st.dataframe(
            history[[
                "difficulty", "score", "elapsed_seconds",
                "mistakes", "completed_at"
            ]].head(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Your completed games will appear here.")