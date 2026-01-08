from database import get_db
from models import Order


def get_all_orders():
    """Return a list of all orders as dicts. Amount is returned as float for JSON compatibility."""
    with get_db() as db:
        orders = db.query(Order).all()
        result = []
        for o in orders:
            amt = float(o.amount) if o.amount is not None else None
            result.append({"id": o.id, "user_id": o.user_id, "amount": amt})
        return result
