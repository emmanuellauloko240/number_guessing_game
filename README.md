# Number Guessing Game

A web-based number guessing game built with **Python, Flask, HTML, CSS, and SQLite**.

Players try to guess a randomly generated secret number within seven attempts. The game includes multiple difficulty levels, a scoring system, player sessions, and a leaderboard.

## Features

- **Player Registration:** Enter a name before starting the game.
- **Three Difficulty Levels:**
  - Easy: 1–50
  - Medium: 1–100
  - Hard: 1–200
- **Limited Attempts:** Players have seven attempts to guess correctly.
- **Guess Feedback:** Receive hints when a guess is too high or too low.
- **Scoring System:** Earn points based on difficulty and unused attempts.
- **Cumulative Scores:** Scores accumulate across game rounds.
- **Leaderboard:** SQLite stores players' highest scores and ranks them.
- **Play Again:** Start another round without losing your cumulative score.
- **Change Player:** Switch players and start a fresh session score.

## Technologies Used

| Technology | Purpose |
| ---------- | ----------------------------- |
| Python     | Game logic and backend        |
| Flask      | Web application framework     |
| HTML       | Page structure                |
| CSS        | Styling and responsive design |
| SQLite     | Leaderboard database          |
| JavaScript | Browser-side interactivity    |

## Getting Started

### Prerequisites

- Python 3 installed
- Git installed

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project folder

```bash
cd number_guessing_game
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

On Linux/macOS:

```bash
source .venv/bin/activate
```

### 5. Install Flask

```bash
pip install Flask
```

### 6. Run the application

```bash
python3 app.py
```

### 7. Open the game

Visit:

```text
http://127.0.0.1:5000/guess-game
```

## How to Play

1. Enter your player name.
2. Select a difficulty level.
3. Guess a number within the displayed range.
4. Use the hints to guide your next guess.
5. Try to guess correctly within seven attempts.
6. Earn points and check your position on the leaderboard.

## Project Structure

```text
number_guessing_game/
│
├── app.py
├── database.py
├── leaderboard.db
│
├── templates/
│   ├── index.html
│   └── leaderboard.html
│
├── static/
│   └── style.css
│
└── README.md
```

*Note: The SQLite database file may be generated automatically when the application runs.*

## What I Learned

Building this project helped me practise:

- Writing Python functions and conditional logic.
- Building web applications with Flask.
- Handling GET and POST requests.
- Managing user sessions.
- Connecting Python applications to SQLite.
- Storing and retrieving data from a database.
- Structuring HTML templates and styling web pages.
- Using Git and GitHub for version control.

## Future Improvements

- Add sound effects.
- Improve the user experience.
- Add more game features.
- Deploy the application online.

## Author

Developed as part of my journey in Python development and AI Engineering.

**Thank you for checking out my project!**