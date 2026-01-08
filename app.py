import os
from flask import Flask, jsonify
from services.user_service import get_all_users
from services.order_service import get_all_orders
from config import SECRET_KEY

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY

@app.route('/users')
def users():
    return jsonify(get_all_users())

@app.route('/orders')
def orders():
    return jsonify(get_all_orders())

if __name__ == '__main__':
    DEBUG = os.getenv('DEBUG', 'False').lower() in ('1', 'true', 'yes')
    app.run(debug=DEBUG)
