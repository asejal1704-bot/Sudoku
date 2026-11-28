
import streamlit as st

from database.db_manager import init_db
from app_pages.dashboard import show_dashboard
from app_pages.play_game import show_game
from app_pages.statistics import show_statistics


# Configure the application.
st.set_page_config(
    page_title="Sudoku Master",
    page_icon="🧩",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS styling.
with open("assets/style.css", "r", encoding="utf-8") as css_file:
    st.markdown(
        f"<style>{css_file.read()}</style>",
        unsafe_allow_html=True
    )

# Initialize the database.
init_db()

# Sidebar navigation.
st.sidebar.title("🧩 Sudoku Master")

player_name = st.sidebar.text_input(
    "Player name",
    value="Player"
).strip()

if not player_name:
    player_name = "Player"

page = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Play Game", "Statistics"]
)

# Display the selected page.
if page == "Dashboard":
    show_dashboard(player_name)

elif page == "Play Game":
    show_game(player_name)

else:
    show_statistics(player_name)

st.sidebar.caption("Built with Python and Streamlit ❤️")
