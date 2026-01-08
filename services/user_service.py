from typing import List, Dict
from database import get_session
from models import User


def get_all_users(limit: int = 100, offset: int = 0) -> List[Dict]:
    """Return a paginated list of users.

    Args:
        limit: maximum number of users to return (sanity-capped by caller)
        offset: number of users to skip
    """
    if limit < 0 or offset < 0:
        raise ValueError("limit and offset must be >= 0")

    with get_session() as db:
        rows = db.query(User).order_by(User.id).limit(limit).offset(offset).all()
        return [{"id": u.id, "name": u.name, "email": u.email} for u in rows]

