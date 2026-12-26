"""All SQL is kept in this file."""
import sqlite3
from contextlib import closing


def run(path, sql, args=()):
    with closing(sqlite3.connect(path)) as con:
        con.row_factory = sqlite3.Row
        with con:                      # commits, or rolls back on error
            cur = con.execute(sql, args)
            return cur.fetchall()


def init(path):
    run(path, """CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL CHECK (amount > 0),
        spent_on TEXT NOT NULL)""")


def add(path, title, category, amount, spent_on):
    run(path, "INSERT INTO expenses (title, category, amount, spent_on) VALUES (?, ?, ?, ?)",
        (title, category, amount, spent_on))


def delete(path, expense_id):
    run(path, "DELETE FROM expenses WHERE id = ?", (expense_id,))


def all_expenses(path):
    return run(path, "SELECT * FROM expenses ORDER BY spent_on DESC, id DESC")


def totals_by_category(path):
    return run(path, "SELECT category, SUM(amount) AS total FROM expenses "
                     "GROUP BY category ORDER BY total DESC")
