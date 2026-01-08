from database import get_db
from models import User


def get_all_users():
    """Return a list of users as dictionaries.

    The function uses a short-lived session and returns simple serializable
    objects suitable for JSON responses.
    """
    with get_db() as db:
        users = db.query(User).all()
        return [{"id": u.id, "name": u.name, "email": u.email} for u in users]
