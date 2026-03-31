from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Connect to database
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Home page - View all expenses
@app.route('/')
def index():
    conn = get_db()
    expenses = conn.execute("SELECT * FROM expenses").fetchall()
    conn.close()
    return render_template("index.html", expenses=expenses)

# Add expense
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        amount = request.form['amount']

        conn = get_db()
        conn.execute("INSERT INTO expenses (title, amount) VALUES (?, ?)", (title, amount))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("add.html")

# Delete expense
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Edit expense
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db()

    if request.method == 'POST':
        title = request.form['title']
        amount = request.form['amount']

        conn.execute("UPDATE expenses SET title=?, amount=? WHERE id=?", (title, amount, id))
        conn.commit()
        conn.close()

        return redirect('/')

    expense = conn.execute("SELECT * FROM expenses WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template("edit.html", expense=expense)

if __name__ == "__main__":
    app.run(debug=True)