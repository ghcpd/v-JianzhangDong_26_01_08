import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///my_database.db")
SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
