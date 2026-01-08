"""User service for database operations."""
from typing import List, Dict, Any
from database import get_db
from models import User


def get_all_users() -> List[Dict[str, Any]]:
    """Retrieve all users from database.
    
    Returns:
        List[Dict]: List of user dictionaries with id, name, and email.
    
    Raises:
        RuntimeError: If database query fails.
    """
    db = next(get_db())
    try:
        return [{"id": u.id, "name": u.name, "email": u.email} for u in db.query(User).all()]
    except Exception as e:
        raise RuntimeError(f"Failed to fetch users: {str(e)}")
