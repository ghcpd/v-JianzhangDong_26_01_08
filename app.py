import os
import logging
from flask import Flask, jsonify
from services.user_service import get_all_users
from services.order_service import get_all_orders

app = Flask(__name__)
app.config.from_object('config')

logging.basicConfig(level=logging.INFO)

@app.route('/users')
def users():
    try:
        return jsonify(get_all_users())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/orders')
def orders():
    try:
        return jsonify(get_all_orders())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG', 'False').lower() == 'true')
