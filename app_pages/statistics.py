import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_manager import get_history


def show_statistics(player_name):
    st.title("Your Statistics")

    columns, rows = get_history(player_name)

    if not rows:
        st.info("Complete a game first. Your statistics will appear here.")
        return

    data = pd.DataFrame(rows, columns=columns)

    left, right = st.columns(2)

    left.metric("Games played", len(data))
    right.metric("Average score", round(data["score"].mean(), 1))

    st.subheader("Score by game")

    score_chart = px.line(
        data.sort_values("id"),
        x="id",
        y="score",
        markers=True,
        title="Your score history"
    )

    st.plotly_chart(score_chart, use_container_width=True)

    st.subheader("Games by difficulty")

    difficulty_counts = (
        data["difficulty"].value_counts().reset_index()
    )

    difficulty_counts.columns = ["difficulty", "games"]

    bar_chart = px.bar(
        difficulty_counts,
        x="difficulty",
        y="games",
        color="difficulty",
        title="Completed games"
    )

    st.plotly_chart(bar_chart, use_container_width=True)

    st.subheader("Game history")

    st.dataframe(
        data[
            [
                "difficulty",
                "score",
                "elapsed_seconds",
                "mistakes",
                "hints",
                "completed_at"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )