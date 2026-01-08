"""Order service for database operations."""
from typing import List, Dict, Any
from database import get_db
from models import Order


def get_all_orders() -> List[Dict[str, Any]]:
    """Retrieve all orders from database.
    
    Returns:
        List[Dict]: List of order dictionaries with id, user_id, and amount.
    
    Raises:
        RuntimeError: If database query fails.
    """
    db = next(get_db())
    try:
        return [{"id": o.id, "user_id": o.user_id, "amount": o.amount} for o in db.query(Order).all()]
    except Exception as e:
        raise RuntimeError(f"Failed to fetch orders: {str(e)}")
