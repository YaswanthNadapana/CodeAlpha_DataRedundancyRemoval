from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database table
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

conn.commit()
conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""
    color = ""

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]

        try:

            conn = sqlite3.connect("users.db")
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO users(name,email) VALUES(?,?)",
                (name, email)
            )

            conn.commit()

            message = "Data Added Successfully!"
            color = "green"

        except:

            message = "Duplicate Email Found!"
            color = "red"

        conn.close()

    # Fetch all users
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        message=message,
        color=color,
        users=users
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)