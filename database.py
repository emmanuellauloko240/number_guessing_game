
import sqlite3


def get_connection():
    connection = sqlite3.connect("leaderboard.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT UNIQUE NOT NULL,
            highest_score INTEGER NOT NULL DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()

def save_score(player_name, score):
    connection = get_connection()

    connection.execute("""
        INSERT INTO leaderboard (player_name, highest_score)
        VALUES (?, ?)
        ON CONFLICT(player_name)
        DO UPDATE SET highest_score = MAX(highest_score, excluded.highest_score)
    """, (player_name, score))

    connection.commit()
    connection.close()


def get_leaderboard():
    connection = get_connection()

    players = connection.execute("""
        SELECT player_name, highest_score
        FROM leaderboard
        ORDER BY highest_score DESC
    """).fetchall()

    connection.close()

    return players

if __name__ == "__main__":
    create_table()

    save_score("EE", 100)
    save_score("Emma", 200)

    players = get_leaderboard()

    for player in players:
        print(player["player_name"], player["highest_score"])