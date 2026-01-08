from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL
from contextlib import contextmanager
import os

# Add sqlite specific connection args when using file-based sqlite
connect_args = {}
if DATABASE_URL.startswith("sqlite:"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine)


@contextmanager
def get_db():
    """Context manager that yields a DB session and ensures it's closed."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create tables automatically in development/test environments
if os.environ.get("CREATE_DB_ON_STARTUP", "1") == "1":
    try:
        # Import models lazily to avoid circular imports
        from models import Base

        Base.metadata.create_all(bind=engine)
    except Exception:
        # Avoid raising on import-time DB creation issues
        pass
