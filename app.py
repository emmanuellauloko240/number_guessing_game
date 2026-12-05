
import random
import os
from flask import Flask, render_template, request, session, redirect
from database import create_table, save_score, get_leaderboard

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-later")

@app.route("/")
def home():
    return redirect("/guess-game")

DIFFICULTY_LEVELS = {
    "Easy": 50,
    "Medium": 100,
    "Hard": 200
}

DIFFICULTY_POINTS = {
    "Easy": 100,
    "Medium": 200,
    "Hard": 300
}

# Create the database table
create_table()


@app.route("/guess-game", methods=["GET", "POST"])
def music_home():

    if "difficulty" not in session:
        session["difficulty"] = "Medium"

    if "secret_number" not in session:
        session["secret_number"] = random.randint(1, 100)

    if "guess_count" not in session:
        session["guess_count"] = 0

    if "game_over" not in session:
        session["game_over"] = False

    if "total_score" not in session:
        session["total_score"] = 0

    if "round_points" not in session:
        session["round_points"] = 0

    message = ""
    guess = ""

    if request.method == "POST":

        if request.form.get("action") == "change_player":
            session.pop("player_name", None)
            session["guess_count"] = 0
            session["game_over"] = False
            session["total_score"] = 0
            session["round_points"] = 0

        elif request.form.get("action") == "change_difficulty":
            difficulty = request.form.get("difficulty")

            if difficulty in DIFFICULTY_LEVELS:
                session["difficulty"] = difficulty
                maximum = DIFFICULTY_LEVELS[difficulty]
                session["secret_number"] = random.randint(1, maximum)
                session["guess_count"] = 0
                session["game_over"] = False
                session["round_points"] = 0
                message = f"Difficulty changed to {difficulty}!"

        elif "player_name" in request.form:
            player_name = request.form.get("player_name", "").strip()

            if player_name:
                session["player_name"] = player_name
                session["guess_count"] = 0
                session["game_over"] = False
                session["round_points"] = 0

                maximum = DIFFICULTY_LEVELS[session["difficulty"]]
                session["secret_number"] = random.randint(1, maximum)

                message = f"Welcome, {player_name}! Let's play 🎮"

        elif request.form.get("action") == "restart":
            maximum = DIFFICULTY_LEVELS[session["difficulty"]]
            session["secret_number"] = random.randint(1, maximum)
            session["guess_count"] = 0
            session["game_over"] = False
            session["round_points"] = 0
            message = "New game started! Good luck 🤓"

        elif session["game_over"]:
            message = "Game over! Click Play Again 🎮"

        else:
            maximum = DIFFICULTY_LEVELS[session["difficulty"]]

            try:
                guess = int(request.form.get("guess", ""))

                if guess < 1 or guess > maximum:
                    message = f"Enter a number between 1 and {maximum}."

                else:
                    session["guess_count"] += 1
                    secret_number = session["secret_number"]

                    if guess == secret_number:
                        message = "Correct🥳"
                        session["game_over"] = True

                        base_points = DIFFICULTY_POINTS[session["difficulty"]]
                        bonus_points = (7 - session["guess_count"]) * 10

                        session["round_points"] = base_points + bonus_points
                        session["total_score"] += session["round_points"]

                        # Save the player's highest score
                        save_score(
                            session["player_name"],
                            session["total_score"]
                        )

                    elif session["guess_count"] >= 7:
                        message = (
                            f"You used all 7 attempts! "
                            f"The secret number was {secret_number} 😌"
                        )
                        session["game_over"] = True

                    elif guess < secret_number:
                        message = "Too low😝"

                    else:
                        message = "Too high🤓"

            except ValueError:
                message = "Please enter a valid number."

    remaining_attempts = 7 - session["guess_count"]

    return render_template(
        "index.html",
        guess=guess,
        message=message,
        guess_count=session["guess_count"],
        remaining_attempts=remaining_attempts,
        game_over=session["game_over"],
        player_name=session.get("player_name", ""),
        won=session["round_points"] > 0,
        difficulty=session["difficulty"],
        maximum=DIFFICULTY_LEVELS[session["difficulty"]],
        total_score=session["total_score"],
        round_points=session["round_points"]
    )


@app.route("/leaderboard")
def leaderboard():
    players = get_leaderboard()

    return render_template(
        "leaderboard.html",
        players=players
    )
    
if __name__ == "__main__":
    app.run(debug=True)
