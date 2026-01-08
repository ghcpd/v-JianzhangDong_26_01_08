import os
from contextlib import contextmanager
from typing import Iterator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL

# For SQLite in multi-threaded test/dev scenarios we set check_same_thread=False
_connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite:") else {}
engine = create_engine(DATABASE_URL, connect_args=_connect_args)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

@contextmanager
def get_session() -> Iterator:
    """Provide a transactional scope around a series of operations.

    Usage:
        with get_session() as db:
            db.add(...)
            db.commit()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db() -> None:
    """Create database tables for all models (idempotent)."""
    # avoid importing models at module import time to keep test-time flexibility
    from models import Base
    Base.metadata.create_all(bind=engine)

