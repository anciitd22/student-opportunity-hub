from pathlib import Path

from flask import Flask

from .db import close_db, ensure_database
from .routes import bp


def create_app() -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY="change-this-secret",
        DATABASE=Path(app.instance_path) / "opportunities.db",
        ADMIN_PASSWORD="change-me",
        SITE_NAME="Student Opportunity Hub",
        CONTACT_EMAIL="hello@example.com",
    )

    app.config.from_prefixed_env()
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    ensure_database(app.config["DATABASE"])
    app.teardown_appcontext(close_db)
    app.register_blueprint(bp)

    return app
