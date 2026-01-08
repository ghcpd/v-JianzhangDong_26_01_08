import os
from typing import Any
from flask import Flask, jsonify, request
from config import FLASK_DEBUG, FLASK_HOST, FLASK_PORT
from services.user_service import get_all_users
from services.order_service import get_all_orders
from database import init_db


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory to make testing and configuration safer."""
    app = Flask(__name__)

    if test_config:
        app.config.update(test_config)

    @app.route("/health")
    def health() -> Any:
        return jsonify({"status": "ok"})

    @app.route('/users')
    def users():
        limit = int(request.args.get("limit", 100))
        offset = int(request.args.get("offset", 0))
        return jsonify(get_all_users(limit=limit, offset=offset))

    @app.route('/orders')
    def orders():
        limit = int(request.args.get("limit", 100))
        offset = int(request.args.get("offset", 0))
        return jsonify(get_all_orders(limit=limit, offset=offset))

    @app.cli.command("init-db")
    def init_db_command() -> None:
        """Initialize the database."""
        init_db()
        print("Database initialized")

    return app


if __name__ == '__main__':
    # initialize DB for local development when running directly
    init_db()
    create_app().run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)

