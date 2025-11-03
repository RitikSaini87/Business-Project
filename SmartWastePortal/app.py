from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"

# SQLite connection
def get_db():
    conn = sqlite3.connect("smart_waste.db")
    conn.row_factory = sqlite3.Row  # enables dictionary-like access
    return conn

@app.route('/')
def home():
    return redirect('/login')

# ---------- SIGNUP ----------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']
        password = request.form['password']

        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO users (name, email, password, city) 
            VALUES (?, ?, ?, ?)
        """, (name, email, password, city))
        db.commit()
        cursor.close()
        db.close()

        return redirect('/login')

    return render_template('signup.html')

# ---------- LOGIN ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT * FROM users WHERE email=? AND password=?
        """, (email, password))
        user = cursor.fetchone()
        cursor.close()
        db.close()

        if user:
            session['user'] = dict(user)  # convert Row object to dict
            return redirect('/dashboard')
        else:
            return render_template('login.html', error="Invalid login credentials!")

    return render_template('login.html')

# ---------- DASHBOARD ----------
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    user = session['user']
    return render_template('dashboard.html', user=user)

# ---------- LOGOUT ----------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
