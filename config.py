import os

# Database URL can be overridden with the environment variable DATABASE_URL.
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///my_database.db')

# It's unsafe to keep secrets in source. Provide SECRET_KEY via environment in production.
SECRET_KEY = os.getenv('SECRET_KEY', 'change-me')

# Flask runtime configuration
FLASK_DEBUG = os.getenv('FLASK_DEBUG', '0') == '1'
HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', '5000'))
