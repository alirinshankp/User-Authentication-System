from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = "secure-secret-key"


def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    db.commit()
    db.close()


# ──────────────────────────────────────────
# REGISTER
# ──────────────────────────────────────────
@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        if not username or not password:
            error = "All fields are required."
        else:
            hashed_password = generate_password_hash(password)
            db = get_db()
            try:
                db.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, hashed_password)
                )
                db.commit()
                return redirect('/login')
            except sqlite3.IntegrityError:
                error = "Username already exists. Please choose another."
            finally:
                db.close()

    return render_template('register.html', error=error)


# ──────────────────────────────────────────
# LOGIN
# ──────────────────────────────────────────
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        db.close()

        if user and check_password_hash(user['password'], password):
            session['user'] = user['username']
            return redirect('/dashboard')
        else:
            error = "Invalid username or password."

    return render_template('login.html', error=error)


# ──────────────────────────────────────────
# DASHBOARD (Protected)
# ──────────────────────────────────────────
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    return render_template('dashboard.html', user=session['user'])


# ──────────────────────────────────────────
# LOGOUT
# ──────────────────────────────────────────
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ──────────────────────────────────────────
# HOME → redirect to register
# ──────────────────────────────────────────
@app.route('/')
def home():
    return redirect('/register')


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
