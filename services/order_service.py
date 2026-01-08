from database import SessionLocal
from models import Order

def get_all_orders():
    with SessionLocal() as db:
        return [{"id": o.id, "user_id": o.user_id, "amount": o.amount} for o in db.query(Order).all()]
