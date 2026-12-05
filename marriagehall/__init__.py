
import os
from urllib.parse import quote_plus

from flask import Flask, send_from_directory

import config
from .models import db
from .errors import register_error_handlers
from .routes import api


def _database_uri():
    if config.USE_MYSQL:
        user = quote_plus(config.MYSQL_USER)
        password = quote_plus(config.MYSQL_PASSWORD)

        return (
            f"mysql+pymysql://{user}:{password}"
            f"@{config.MYSQL_HOST}:{config.MYSQL_PORT}"
            f"/{config.MYSQL_DATABASE}?charset=utf8mb4"
        )

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sqlite_path = os.path.join(base, config.SQLITE_FILE)

    return "sqlite:///" + sqlite_path.replace("\\", "/")


def create_app():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    app = Flask(
        __name__,
        static_folder=os.path.join(base, "static"),
        static_url_path=""
    )

    app.json.sort_keys = False

    app.config["SQLALCHEMY_DATABASE_URI"] = _database_uri()
    app.config["SQLALCHEMY_ECHO"] = config.SHOW_SQL
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "pool_pre_ping": True
    }

    if config.USE_MYSQL and config.MYSQL_USE_SSL:
        if not os.path.isfile(config.MYSQL_SSL_CA):
            raise FileNotFoundError(
                f"TiDB CA certificate not found: {config.MYSQL_SSL_CA}"
            )

        app.config["SQLALCHEMY_ENGINE_OPTIONS"]["connect_args"] = {
            "ssl_ca": config.MYSQL_SSL_CA,
            "ssl_verify_cert": True,
            "ssl_verify_identity": True
        }

    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(api)
    register_error_handlers(app)

    @app.route("/")
    def home():
        return send_from_directory(app.static_folder, "index.html")

    return app
