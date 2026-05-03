from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    database="moj_velky_projekt",
    user="moj_velky_projekt_user",
    password="wELkRf1GyjvJjNqmr8QbvJCY0GtpoRBc",
    host="dpg-d7ng6ehkh4rs73b6a5i0-a.oregon-postgres.render.com",
    port="5432"
)

# 🔵 GET všetkých userov
@app.route("/users", methods=["GET"])
def get_users():
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    data = cur.fetchall()
    cur.close()

    return jsonify(data)


# 🟢 BONUS: pridanie usera
@app.route("/add_user", methods=["POST"])
def add_user():
    data = request.json
    meno = data["meno"]
    vek = data["vek"]

    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (meno, vek) VALUES (%s, %s)",
        (meno, vek)
    )
    conn.commit()
    cur.close()

    return {"status": "ok"}


# 🟡 BONUS: seed (spustíš len raz manuálne)
@app.route("/seed")
def seed():
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO users (meno, vek)
    VALUES ('Jano', 20), ('Peter', 25);
    """)

    conn.commit()
    cur.close()

    return "Seed hotový"


# 🧠 vytvorenie tabuľky (bez insertu!)
def init_db():
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        meno TEXT,
        vek INTEGER
    );
    """)

    conn.commit()
    cur.close()


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
