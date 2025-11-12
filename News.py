from flask import Flask, render_template, redirect, flash, request, url_for
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3

def init_db():
    connection = sqlite3.connect("news.db")
    cursor = connection.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS news(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    ''')
    connection.commit()
    connection.close()

init_db()

app = Flask(__name__)
app.secret_key = "my-very-secret-key"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        connection = sqlite3.connect("news.db")
        cursor = connection.cursor()
        cursor.execute("SELECT password FROM news WHERE username = ?", (username,))
        result = cursor.fetchone()
        connection.close()

        if result and check_password_hash(result[0], password):
            flash("Login Successful", "success")
            return redirect(url_for("front_page"))
        else:
            flash("Incorrect Credentials", "error")
            return redirect(url_for("home"))

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            flash("Password does not match", "error")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        try:
            connection = sqlite3.connect("news.db")
            cursor = connection.cursor()
            cursor.execute("INSERT INTO news(username, password) VALUES(?, ?)", (username, hashed_password))
            connection.commit()
            connection.close()

            flash("Registration Successful", "success")
            return redirect(url_for("home"))

        except sqlite3.IntegrityError:
            flash("Username already exists", "error")
            return redirect(url_for("register"))

    return render_template("register.html")

@app.route("/front_page")
def front_page():
    return render_template("front_page.html")

@app.route("/politics")
def politics():
    return render_template("politics.html")

@app.route("/economy")
def economy():
    return render_template("economy.html")

@app.route("/culture")
def culture():
    return render_template("culture.html")

@app.route("/sports")
def sports():
    return render_template("sports.html")

@app.route("/technology")
def technology():
    return render_template("technology.html")

@app.route("/weather")
def weather():
    return render_template("weather.html")

@app.route("/health")
def health():
    return render_template("health.html")

@app.route("/education")
def education():
    return render_template("education.html")

@app.route("/entertainment")
def entertainment():
    return render_template("entertainment.html")

if __name__ == "__main__":
    app.run(debug=True)