
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / 'books.db'

app = Flask(__name__)
app.secret_key = 'dev-key-change-this'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', books=books)

@app.route('/book/<int:book_id>')
def view_book(book_id):
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (book_id,)).fetchone()
    conn.close()
    if book is None:
        flash('Book not found', 'warning')
        return redirect(url_for('index'))
    return render_template('view.html', book=book)

@app.route('/add', methods=('GET', 'POST'))
def add_book():
    if request.method == 'POST':
        title = request.form['title'].strip()
        author = request.form['author'].strip()
        category = request.form['category'].strip()
        quantity = request.form.get('quantity', '0').strip() or '0'
        if not title:
            flash('Title is required!', 'danger')
        else:
            conn = get_db_connection()
            conn.execute('INSERT INTO books (title, author, category, quantity) VALUES (?, ?, ?, ?)', 
                        (title, author, category, int(quantity)))
            conn.commit()
            conn.close()
            flash('Book added successfully', 'success')
            return redirect(url_for('index'))
    return render_template('add_edit.html', action='Add', book=None)

@app.route('/edit/<int:book_id>', methods=('GET', 'POST'))
def edit_book(book_id):
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (book_id,)).fetchone()
    if book is None:
        conn.close()
        flash('Book not found', 'warning')
        return redirect(url_for('index'))

    if request.method == 'POST':
        title = request.form['title'].strip()
        author = request.form['author'].strip()
        category = request.form['category'].strip()
        quantity = request.form.get('quantity', '0').strip() or '0'
        if not title:
            flash('Title is required!', 'danger')
        else:
            conn.execute('UPDATE books SET title=?, author=?, category=?, quantity=? WHERE id=?',
                         (title, author, category, int(quantity), book_id))
            conn.commit()
            conn.close()
            flash('Book updated successfully', 'success')
            return redirect(url_for('view_book', book_id=book_id))
    conn.close()
    return render_template('add_edit.html', action='Edit', book=book)

@app.route('/delete/<int:book_id>', methods=('POST',))
def delete_book(book_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM books WHERE id = ?', (book_id,))
    conn.commit()
    conn.close()
    flash('Book deleted', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # create DB if not exists
    if not DB_PATH.exists():
        from init_db import init_db
        init_db()
    app.run(debug=True)
