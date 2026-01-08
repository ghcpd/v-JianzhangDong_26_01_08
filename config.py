import os

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///my_database.db')

# SECRET_KEY should never be hard-coded; require it to be present in the environment
SECRET_KEY = os.getenv('SECRET_KEY')
if not SECRET_KEY:
    raise RuntimeError('SECRET_KEY must be set in the environment for security')
