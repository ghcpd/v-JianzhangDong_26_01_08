from database import get_db
from models import User

def get_all_users():
    with get_db() as db:
        return [{"id": u.id, "name": u.name, "email": u.email} for u in db.query(User).all()]
