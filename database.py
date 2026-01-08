from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from config import DATABASE_URL
from typing import Generator

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def get_db() -> Generator[Session, None, None]:
    """Get database session. Yields session and ensures cleanup.
    
    Yields:
        Session: SQLAlchemy database session.
        
    Raises:
        Exception: Any database-related exceptions after rollback.
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise
    finally:
        db.close()
