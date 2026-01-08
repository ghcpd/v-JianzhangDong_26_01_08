import os
import logging
from flask import Flask, jsonify
from services.user_service import get_all_users
from services.order_service import get_all_orders

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route('/users')
def users():
    return jsonify(get_all_users())


@app.route('/orders')
def orders():
    return jsonify(get_all_orders())


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    host = os.environ.get("FLASK_HOST", "0.0.0.0")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    app.run(debug=debug, host=host, port=port)
