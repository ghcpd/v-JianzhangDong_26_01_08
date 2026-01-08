import os

DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///my_database.db')
SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-key')
