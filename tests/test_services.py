from decimal import Decimal

from models import User, Order

from services.user_service import get_all_users
from services.order_service import get_all_orders


def test_get_all_users_returns_users(in_memory_db):
    SessionLocal = in_memory_db
    s = SessionLocal()
    u = User(name="Alice", email="alice@example.com")
    s.add(u)
    s.commit()
    s.close()

    users = get_all_users()
    assert isinstance(users, list)
    assert users and users[0]["email"] == "alice@example.com"


def test_get_all_orders_returns_orders(in_memory_db):
    SessionLocal = in_memory_db
    s = SessionLocal()
    u = User(name="Bob", email="bob@example.com")
    s.add(u)
    s.commit()
    o = Order(user_id=u.id, amount=Decimal("19.99"))
    s.add(o)
    s.commit()
    s.close()

    orders = get_all_orders()
    assert isinstance(orders, list)
    assert orders and abs(orders[0]["amount"] - 19.99) < 0.001
