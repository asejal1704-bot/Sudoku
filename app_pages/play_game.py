
import time
import uuid
import streamlit as st

from game.generator import generate_puzzle
from game.validator import find_conflicts, is_complete_and_valid
from game.scoring import calculate_score
from database.db_manager import save_game
from utils.helpers import copy_board, format_time


def start_new_game(difficulty):
    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.game_id = str(uuid.uuid4())[:8]
    st.session_state.puzzle = copy_board(puzzle)
    st.session_state.solution = copy_board(solution)
    st.session_state.board = copy_board(puzzle)

    st.session_state.difficulty = difficulty
    st.session_state.started_at = time.time()
    st.session_state.elapsed_before_pause = 0
    st.session_state.paused = False

    st.session_state.selected_cell = None
    st.session_state.selected_number = None

    st.session_state.mistakes = 0
    st.session_state.hints = 0

    st.session_state.undo_stack = []
    st.session_state.redo_stack = []

    st.session_state.completed = False
    st.session_state.saved = False
    st.session_state.notice = "New puzzle ready. Good luck!"


def ensure_game():
    if "board" not in st.session_state or "game_id" not in st.session_state:
        start_new_game("Easy")


def elapsed_seconds():
    saved = st.session_state.elapsed_before_pause

    if st.session_state.paused:
        return int(saved)

    return int(saved + time.time() - st.session_state.started_at)


def record_change(row, col, value):
    board = st.session_state.board

    if st.session_state.puzzle[row][col] != 0:
        return

    old_value = board[row][col]

    if old_value == value:
        return

    st.session_state.undo_stack.append(copy_board(board))
    st.session_state.redo_stack.clear()

    board[row][col] = int(value)

    conflicts = find_conflicts(board)

    if (row, col) in conflicts:
        st.session_state.mistakes += 1


def show_board():
    st.markdown("### 🎯 Sudoku Board")

    for block_row in range(3):
        block_columns = st.columns(3, gap="small")

        for block_col in range(3):
            with block_columns[block_col]:
                cell_columns = st.columns(3, gap="small")

                for local_row in range(3):
                    for local_col in range(3):

                        row = block_row * 3 + local_row
                        col = block_col * 3 + local_col

                        value = st.session_state.board[row][col]
                        key = f"cell_{st.session_state.game_id}_{row}_{col}"

                        with cell_columns[local_col]:

                            if st.session_state.puzzle[row][col] != 0:
                                st.markdown(
                                    f"""
                                    <div style="
                                        background-color: #C87598;
                                        color: white;
                                        text-align: center;
                                        font-size: 20px;
                                        font-weight: bold;
                                        padding: 8px 0;
                                        border-radius: 8px;
                                        min-height: 38px;
                                    ">
                                        {value}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            else:
                                label = str(value) if value != 0 else " "

                                if st.button(
                                    label,
                                    key=key,
                                    use_container_width=True,
                                    type="primary"
                                ):
                                    st.session_state.selected_cell = (row, col)
                                    st.rerun()

    st.markdown("---")
    st.markdown("### 🎀 Choose Your Number")

    selected_cell = st.session_state.selected_cell

    if selected_cell is not None:
        row, col = selected_cell
        st.info(f"Selected box: Row {row + 1}, Column {col + 1}")
    else:
        st.caption("First select an empty box from the Sudoku board.")

    number_columns = st.columns(9)

    for number in range(1, 10):
        with number_columns[number - 1]:

            if st.button(
                str(number),
                key=f"number_{st.session_state.game_id}_{number}",
                use_container_width=True,
                disabled=selected_cell is None
            ):
                row, col = selected_cell

                record_change(row, col, number)

                st.session_state.selected_cell = None
                st.rerun()

    if st.button(
        "Clear Selected Box",
        disabled=selected_cell is None,
        use_container_width=True
    ):
        row, col = selected_cell

        record_change(row, col, 0)

        st.session_state.selected_cell = None
        st.rerun()


def show_game(player_name):

    ensure_game()

    st.title("🧩 Let's Play Sudoku!")

    st.markdown(
        "Welcome to your puzzle challenge! Fill the empty boxes "
        "with numbers from 1 to 9."
    )

    with st.expander("📖 How to play? Click here for instructions", expanded=True):

        st.markdown("""
        **Your goal:** Complete the 9 × 9 Sudoku grid.

        1. Fill every empty box with a number from 1 to 9.
        2. Every row must contain numbers 1–9 without repetition.
        3. Every column must contain numbers 1–9 without repetition.
        4. Every 3 × 3 box must also contain numbers 1–9 without repetition.

        **Game controls:**
        - ↩️ Undo: Undo your last move.
        - ↪️ Redo: Restore an undone move.
        - 💡 Hint: Reveal one correct number.
        - ⏸️ Pause: Pause or resume your game.
        - ✅ Check Board: Check your puzzle.

        **Tip:** Start with Easy difficulty if you are a beginner!
        """)

    with st.sidebar:

        st.subheader("New challenge")

        difficulty = st.selectbox(
            "Difficulty",
            ["Easy", "Medium", "Hard"],
            key="new_difficulty"
        )

        if st.button("Generate new game", use_container_width=True):
            start_new_game(difficulty)
            st.rerun()

    if st.session_state.completed:

        st.success("🎉 Puzzle completed!")

        st.metric("Final Score", st.session_state.final_score)

        st.button(
            "Start another game",
            on_click=start_new_game,
            args=(st.session_state.difficulty,)
        )

        return

    elapsed = elapsed_seconds()

    c1, c2, c3 = st.columns(3)

    c1.metric("Difficulty", st.session_state.difficulty)
    c2.metric("Time", format_time(elapsed))
    c3.metric("Mistakes", st.session_state.mistakes)

    if st.session_state.paused:
        st.warning("Game paused. Resume when you are ready.")
    else:
        show_board()

    control1, control2, control3, control4 = st.columns(4)

    with control1:

        if st.button(
            "↩️ Undo",
            use_container_width=True,
            disabled=not st.session_state.undo_stack or st.session_state.paused
        ):
            st.session_state.redo_stack.append(
                copy_board(st.session_state.board)
            )

            st.session_state.board = st.session_state.undo_stack.pop()
            st.rerun()

    with control2:

        if st.button(
            "↪️ Redo",
            use_container_width=True,
            disabled=not st.session_state.redo_stack or st.session_state.paused
        ):
            st.session_state.undo_stack.append(
                copy_board(st.session_state.board)
            )

            st.session_state.board = st.session_state.redo_stack.pop()
            st.rerun()

    with control3:

        has_empty_cells = any(
            0 in row for row in st.session_state.board
        )

        if st.button(
            "💡 Hint",
            use_container_width=True,
            disabled=st.session_state.paused or not has_empty_cells
        ):

            selected = st.session_state.selected_cell

            if (
                selected is not None
                and st.session_state.board[selected[0]][selected[1]] == 0
            ):
                row, col = selected

            else:
                row, col = next(
                    (r, c)
                    for r in range(9)
                    for c in range(9)
                    if st.session_state.board[r][c] == 0
                )

            st.session_state.undo_stack.append(
                copy_board(st.session_state.board)
            )

            st.session_state.redo_stack.clear()

            st.session_state.board[row][col] = (
                st.session_state.solution[row][col]
            )

            st.session_state.selected_cell = None
            st.session_state.hints += 1
            st.session_state.notice = "💡 Correct number revealed!"

            st.rerun()

    with control4:

        pause_label = "Resume" if st.session_state.paused else "Pause"

        if st.button(pause_label, use_container_width=True):

            if st.session_state.paused:
                st.session_state.started_at = time.time()
                st.session_state.paused = False

            else:
                st.session_state.elapsed_before_pause = elapsed_seconds()
                st.session_state.paused = True

            st.rerun()

    st.markdown("---")

    if st.button("✅ Check Board", use_container_width=True):

        conflicts = find_conflicts(st.session_state.board)

        empty_cells = [
            (r, c)
            for r in range(9)
            for c in range(9)
            if st.session_state.board[r][c] == 0
        ]

        if conflicts:

            st.error(
                f"Found {len(conflicts)} conflicting cells. "
                "Please correct them."
            )

        elif empty_cells:

            st.warning(
                f"{len(empty_cells)} boxes are still empty. Keep going!"
            )

        elif is_complete_and_valid(st.session_state.board):

            final_time = elapsed_seconds()

            score = calculate_score(
                st.session_state.difficulty,
                final_time,
                st.session_state.mistakes,
                st.session_state.hints
            )

            st.session_state.completed = True
            st.session_state.final_score = score

            if not st.session_state.saved:

                save_game(
                    player_name,
                    st.session_state.difficulty,
                    score,
                    final_time,
                    st.session_state.mistakes,
                    st.session_state.hints
                )

                st.session_state.saved = True

            st.balloons()
            st.success("🎉 Congratulations! You solved the Sudoku!")
            st.metric("Your Score", score)

            st.rerun()

        else:
            st.error("The board is not correct yet.")

    if st.session_state.get("notice"):
        st.caption(st.session_state.notice)

    st.caption(
        "Timer updates when the app reruns after an action."
    )
