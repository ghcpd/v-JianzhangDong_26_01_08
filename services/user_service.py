from database import get_db
from models import User


def get_all_users():
    """Return a list of all users as dicts."""
    with get_db() as db:
        users = db.query(User).all()
        return [{"id": u.id, "name": u.name, "email": u.email} for u in users]
