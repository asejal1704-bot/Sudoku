# 🎀 Sudoku Master

An interactive and user-friendly Sudoku game built using **Python and Streamlit**. Challenge yourself with multiple difficulty levels, track your performance, and improve your problem-solving skills.

🔗 **Live Demo:** https://sudoku-game-master.streamlit.app/

## ✨ Features

- 🎮 **Multiple Difficulty Levels** – Easy, Medium and Hard.
- 🧩 **Interactive Sudoku Grid** – Select cells and fill numbers using the number selection panel.
- 💡 **Hint System** – Get help by revealing a correct number.
- ↩️ **Undo & Redo** – Undo or restore your previous moves.
- ⏸️ **Pause & Resume** – Control your game whenever needed.
- ✅ **Move Validation** – Identify conflicting entries.
- ⏱️ **Game Timer** – Track the time taken to solve puzzles.
- 🏆 **Scoring System** – Earn scores based on your performance.
- 📊 **Dashboard & Statistics** – View game history and performance.
- 🎨 **Pastel-Themed Interface** – Enjoy a clean and attractive design.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| SQLite | Game history storage |
| Pandas | Data handling |
| Plotly | Data visualization |

## 📁 Project Structure

```text
Sudoku_Master/
│
├── app.py
├── requirements.txt
├── README.md
│
├── game/
│   ├── generator.py
│   ├── solver.py
│   ├── validator.py
│   └── scoring.py
│
├── database/
│   └── db_manager.py
│
├── app_pages/
│   ├── dashboard.py
│   ├── play_game.py
│   └── statistics.py
│
├── utils/
│   └── helpers.py
│
└── assets/
    └── style.css
```

## 🚀 Run Locally

Follow these steps to run Sudoku Master on your computer.

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd Sudoku-Master
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```powershell
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## 🎯 Project Objective

The objective of Sudoku Master is to provide an engaging platform where users can enjoy Sudoku puzzles, improve logical thinking, and track their gaming performance through an interactive interface.

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

👉 https://sudoku-game-master.streamlit.app/

## 👩‍💻 Developer

Developed as a Python-based project to explore application development, problem-solving, database integration, and interactive data visualization.

---

⭐ If you like this project, consider giving the repository a star!