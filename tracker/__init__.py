import logging
import os

from flask import Flask

from . import db
from .routes import bp


def create_app(db_file=None):
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    app = Flask(__name__)
    app.config["DB_FILE"] = db_file or os.getenv("DB_FILE", "expenses.db")
    app.secret_key = os.getenv("SECRET_KEY", "dev-only-key")   # used for flash messages
    db.init(app.config["DB_FILE"])
    app.register_blueprint(bp)
    return app
