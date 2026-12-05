import os
from urllib.parse import quote_plus

from flask import Flask, send_from_directory

import config
from .models import db
from .errors import register_error_handlers
from .routes import api


def _database_uri():
    if config.USE_MYSQL:
        return (
            f"mysql+pymysql://{config.MYSQL_USER}:{quote_plus(config.MYSQL_PASSWORD)}"
            f"@{config.MYSQL_HOST}:{config.MYSQL_PORT}/{config.MYSQL_DATABASE}?charset=utf8mb4"
        )
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return "sqlite:///" + os.path.join(base, config.SQLITE_FILE)


def _create_mysql_database_if_missing():
    """Equivalent of ?createDatabaseIfNotExist=true in the JDBC URL."""
    import pymysql

    conn = pymysql.connect(
        host=config.MYSQL_HOST,
        port=config.MYSQL_PORT,
        user=config.MYSQL_USER,
        password=config.MYSQL_PASSWORD,
    )
    try:
        with conn.cursor() as cur:
            cur.execute(
                f"CREATE DATABASE IF NOT EXISTS `{config.MYSQL_DATABASE}` "
                "CHARACTER SET utf8mb4"
            )
        conn.commit()
    finally:
        conn.close()


def create_app():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    app = Flask(
        __name__,
        static_folder=os.path.join(base, "static"),
        static_url_path="",          # serve /style.css, /app.js, /booking.html ... from the root
    )
    app.json.sort_keys = False       # keep hall order exactly as in the catalog

    if config.USE_MYSQL:
        _create_mysql_database_if_missing()

    app.config["SQLALCHEMY_DATABASE_URI"] = _database_uri()
    app.config["SQLALCHEMY_ECHO"] = config.SHOW_SQL
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()              # like hibernate ddl-auto=update

    app.register_blueprint(api)
    register_error_handlers(app)

    @app.route("/")
    def home():
        return send_from_directory(app.static_folder, "index.html")

    return app
