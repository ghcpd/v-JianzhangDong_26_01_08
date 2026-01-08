from flask import Flask, jsonify
from services.user_service import get_all_users
from services.order_service import get_all_orders

app = Flask(__name__)

@app.route('/users')
def users():
    return jsonify(get_all_users())

@app.route('/orders')
def orders():
    return jsonify(get_all_orders())

if __name__ == '__main__':
    app.run(debug=True)
