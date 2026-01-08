from typing import List, Dict
from decimal import Decimal
from database import get_session
from models import Order


def _to_decimal(value) -> Decimal:
    # SQLAlchemy may return Decimal or numeric-like; coerce for consumers/tests
    return Decimal(value)


def get_all_orders(limit: int = 100, offset: int = 0) -> List[Dict]:
    if limit < 0 or offset < 0:
        raise ValueError("limit and offset must be >= 0")

    with get_session() as db:
        rows = db.query(Order).order_by(Order.id).limit(limit).offset(offset).all()
        return [{"id": o.id, "user_id": o.user_id, "amount": float(_to_decimal(o.amount))} for o in rows]

