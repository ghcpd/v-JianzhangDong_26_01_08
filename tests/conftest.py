import os
import sys
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Ensure project root is importable in test runs
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from models import Base, User, Order


@pytest.fixture(scope="function")
def in_memory_db(tmp_path, monkeypatch):
    """Create an in-memory sqlite DB and patch database.get_db to use it."""
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine)

    from contextlib import contextmanager

    @contextmanager
    def get_db_test():
        session = SessionLocal()
        try:
            yield session
        finally:
            session.close()

    # monkeypatching the get_db in database module happens in tests that import it
    import database as _database

    monkeypatch.setattr(_database, "get_db", get_db_test)
    
    # Also patch the services modules which imported get_db at import time
    import services.user_service as _user_service
    import services.order_service as _order_service

    monkeypatch.setattr(_user_service, "get_db", get_db_test)
    monkeypatch.setattr(_order_service, "get_db", get_db_test)

    return SessionLocal
