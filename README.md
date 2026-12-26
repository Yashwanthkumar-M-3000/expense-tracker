# Expense Tracker

A web app to add, view and delete expenses and see totals by category. Built with Python, Flask and SQLite.

Live: <https://expense-tracker-4vxf.onrender.com/>
Demo video: <https://drive.google.com/file/d/1hzdlMejyycMB7ffkqQkd3evTcUnMxJGK/view?usp=sharing>

## Setup
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000. Run tests with `python -m pytest`.

## Architecture
    Browser -> routes.py -> validation.py -> db.py -> SQLite

| File | Work |
|---|---|
| app.py | starts the app |
| tracker/__init__.py | app setup and logging |
| tracker/routes.py | pages and error handling |
| tracker/validation.py | checks user input |
| tracker/db.py | all SQL queries |
| tracker/templates/index.html | the page |

## Database schema: expenses
| Column | Type | Rule |
|---|---|---|
| id | INTEGER | primary key |
| title | TEXT | required |
| category | TEXT | required |
| amount | REAL | more than 0 |
| spent_on | TEXT | date, YYYY-MM-DD |

## Deploy (Render)
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Set a `SECRET_KEY` environment variable.

## Limitations
This is a demo. It has no login, so everyone sees the same list. On Render's free plan the SQLite data is lost when the service restarts or sleeps.

M. YASHWANTHKUMAR, II Year ECE, Sasurie College of Engineering
