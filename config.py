import os

# Use environment variables for configuration to avoid hard-coded secrets
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///my_database.db")
# SECRET_KEY should come from env var in production
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
