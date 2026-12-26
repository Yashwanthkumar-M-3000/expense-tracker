import logging
import sqlite3
from datetime import date

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for

from . import db
from .validation import CATEGORIES, parse_expense

bp = Blueprint("main", __name__)
log = logging.getLogger(__name__)


@bp.get("/")
def index():
    path = current_app.config["DB_FILE"]
    rows = db.all_expenses(path)
    return render_template("index.html", rows=rows, totals=db.totals_by_category(path),
                           total=sum(r["amount"] for r in rows),
                           categories=CATEGORIES, today=date.today().isoformat())


@bp.post("/add")
def add():
    try:
        values = parse_expense(request.form)
        db.add(current_app.config["DB_FILE"], *values)
        log.info("Added expense in %s", values[1])
    except ValueError as e:
        log.warning("Rejected input: %s", e)
        flash(str(e))
    return redirect(url_for("main.index"))


@bp.post("/delete/<int:expense_id>")
def delete(expense_id):
    db.delete(current_app.config["DB_FILE"], expense_id)
    log.info("Deleted expense %s", expense_id)
    return redirect(url_for("main.index"))


@bp.app_errorhandler(sqlite3.Error)
def database_error(e):
    log.exception("Database error")
    return "Something went wrong with the database. Please try again.", 500
