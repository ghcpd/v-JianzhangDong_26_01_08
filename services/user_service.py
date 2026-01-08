from database import SessionLocal
from models import User

def get_all_users():
    with SessionLocal() as db:
        return [{"id": u.id, "name": u.name, "email": u.email} for u in db.query(User).all()]
