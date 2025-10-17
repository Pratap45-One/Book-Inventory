
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent / 'books.db'

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            category TEXT,
            quantity INTEGER DEFAULT 0
        )
    ''')
    # sample data
    sample = [
        ('Clean Code', 'Robert C. Martin', 'Programming', 3),
        ('Fluent Python', 'Luciano Ramalho', 'Programming', 2),
        ('The Pragmatic Programmer', 'Andrew Hunt', 'Programming', 1),
    ]
    cur.executemany('INSERT INTO books (title, author, category, quantity) VALUES (?, ?, ?, ?)', sample)
    conn.commit()
    conn.close()
    print('Initialized database at', DB)

if __name__ == '__main__':
    init_db()
