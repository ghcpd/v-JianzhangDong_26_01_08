import os
from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL

# Create engine with sensible defaults. When using SQLite in-memory or file mode,
# pass connect_args to avoid check_same_thread issues in tests.
connect_args = {}
if DATABASE_URL.startswith('sqlite'):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

@contextmanager
def get_db():
    """Provide a transactional scope around a series of operations."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Import Base here to avoid circular imports in other modules that import database.
def init_db(base, engine_override=None, seed=True):
    """Create database tables (if missing) and optionally seed minimal data.

    The function accepts the declarative base so callers (tests) can control
    where the schema comes from.
    """
    eng = engine_override or engine
    base.metadata.create_all(bind=eng)

    if not seed:
        return

    # Seed minimal data only when the tables are empty.
    from models import User, Order
    with get_db() as db:
        users_exist = db.query(User).first() is not None
        if users_exist:
            return

        u1 = User(name='Alice', email='alice@example.com')
        u2 = User(name='Bob', email='bob@example.com')
        db.add_all([u1, u2])
        db.flush()

        o1 = Order(user_id=u1.id, amount=10.5)
        o2 = Order(user_id=u2.id, amount=20.0)
        db.add_all([o1, o2])
        db.commit()
