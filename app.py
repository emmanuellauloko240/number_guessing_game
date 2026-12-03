
import random
import os
from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-later")


@app.route("/guess-game", methods=["GET", "POST"])
def music_home():

    if "secret_number" not in session:
        session["secret_number"] = random.randint(1, 100)

    if "guess_count" not in session:
        session["guess_count"] = 0

    if "game_over" not in session:
        session["game_over"] = False

    message = ""
    guess = ""
    won = False

    if request.method == "POST":

        if request.form.get("action") == "change_player":
            session.pop("player_name", None)
            session["guess_count"] = 0
            session["game_over"] = False
            session["secret_number"] = random.randint(1, 100)

        elif "player_name" in request.form:
            player_name = request.form.get("player_name", "").strip()

            if player_name:
                session["player_name"] = player_name
                session["secret_number"] = random.randint(1, 100)
                session["guess_count"] = 0
                session["game_over"] = False
                message = f"Welcome, {player_name}! Let's play 🎮"

        elif request.form.get("action") == "restart":
            session["secret_number"] = random.randint(1, 100)
            session["guess_count"] = 0
            session["game_over"] = False
            message = "New game started! Good luck 🤓"

        elif session["game_over"]:
            message = "Game over! Click Play Again 🎮"

        else:
            try:
                guess = int(request.form.get("guess", ""))

                if guess < 1 or guess > 100:
                    message = "Enter a number between 1 and 100."

                else:
                    session["guess_count"] += 1
                    secret_number = session["secret_number"]

                    if guess == secret_number:
                        message = "Correct🥳"
                        session["game_over"] = True
                        won = True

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
        won=won
    )


if __name__ == "__main__":
    app.run(debug=True)
