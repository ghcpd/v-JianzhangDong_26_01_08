from database import get_db
from models import Order


def get_all_orders():
    """Return a list of orders as dictionaries."""
    with get_db() as db:
        orders = db.query(Order).all()
        return [{"id": o.id, "user_id": o.user_id, "amount": o.amount} for o in orders]
