"""Flask application with user and order endpoints."""
from flask import Flask, jsonify, Response
from services.user_service import get_all_users
from services.order_service import get_all_orders

app = Flask(__name__)


@app.route('/users')
def users() -> Response:
    """Get all users.
    
    Returns:
        Response: JSON response with list of users or error message with status 500.
    """
    try:
        return jsonify(get_all_users())
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/orders')
def orders() -> Response:
    """Get all orders.
    
    Returns:
        Response: JSON response with list of orders or error message with status 500.
    """
    try:
        return jsonify(get_all_orders())
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=False)
