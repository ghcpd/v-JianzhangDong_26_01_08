from app import create_app
from database import init_db
from models import Base


def test_endpoints_return_seeded_data():
    # Ensure schema exists and minimal data is present
    init_db(Base, seed=True)

    app = create_app()
    client = app.test_client()

    r = client.get('/health')
    assert r.status_code == 200 and r.get_json().get('status') == 'ok'

    r = client.get('/users')
    assert r.status_code == 200
    users = r.get_json()
    assert isinstance(users, list) and len(users) >= 1

    r = client.get('/orders')
    assert r.status_code == 200
    orders = r.get_json()
    assert isinstance(orders, list) and len(orders) >= 1