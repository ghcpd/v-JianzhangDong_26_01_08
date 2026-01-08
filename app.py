import os
from flask import Flask, jsonify
from services.user_service import get_all_users
from services.order_service import get_all_orders
from config import SECRET_KEY, FLASK_DEBUG, HOST, PORT


def create_app():
    """Factory to create and configure the Flask application for testing and production."""
    app = Flask(__name__)
    app.config['SECRET_KEY'] = SECRET_KEY
    app.config['TESTING'] = False

    @app.route('/health')
    def health():
        return jsonify({"status": "ok"})

    @app.route('/users')
    def users():
        return jsonify(get_all_users())

    @app.route('/orders')
    def orders():
        return jsonify(get_all_orders())

    return app


app = create_app()


if __name__ == '__main__':
    # Read debug/host/port from environment (useful for containers and CI)
    app.run(host=HOST, port=PORT, debug=FLASK_DEBUG)
