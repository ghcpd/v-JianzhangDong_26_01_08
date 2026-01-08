from decimal import Decimal
from models import User, Order


def test_service_and_endpoints(client, db_session):
    # seed DB
    u = User(name='alice', email='alice@example.com')
    db_session.add(u)
    db_session.flush()
    o = Order(user_id=u.id, amount=Decimal('12.34'))
    db_session.add(o)
    db_session.commit()

    # service-level
    from services.user_service import get_all_users
    from services.order_service import get_all_orders

    users = get_all_users()
    assert isinstance(users, list) and users[0]['email'] == 'alice@example.com'

    orders = get_all_orders()
    assert isinstance(orders, list) and round(orders[0]['amount'], 2) == 12.34

    # endpoints
    rv = client.get('/users')
    assert rv.status_code == 200
    assert rv.is_json and rv.get_json()[0]['email'] == 'alice@example.com'

    rv = client.get('/orders')
    assert rv.status_code == 200
    assert rv.is_json and float(rv.get_json()[0]['amount']) == 12.34

    # health
    rv = client.get('/health')
    assert rv.status_code == 200
    assert rv.get_json()['status'] == 'ok'
