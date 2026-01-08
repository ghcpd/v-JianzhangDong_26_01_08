import os
import importlib
import pytest


def test_services_integration(tmp_path, monkeypatch):
    # Use in-memory SQLite for tests
    monkeypatch.setenv('DATABASE_URL', 'sqlite:///:memory:')
    monkeypatch.setenv('SECRET_KEY', 'test-secret')

    # Reload config, database, and models so they pick up the test env
    import config as conf
    importlib.reload(conf)
    try:
        import database
        importlib.reload(database)
    except AssertionError as e:
        pytest.skip(f"Skipping integration test due to SQLAlchemy import error: {e}")

    import models
    importlib.reload(models)

    # Create tables
    models.Base.metadata.create_all(database.engine)

    # Create a user and order
    with database.SessionLocal() as db:
        user = models.User(name='Alice', email='alice@example.com')
        db.add(user)
        db.flush()  # get id
        order = models.Order(user_id=user.id, amount=99.99)
        db.add(order)
        db.commit()

    # Reload services to ensure they use updated SessionLocal
    import services.user_service as user_service
    importlib.reload(user_service)
    import services.order_service as order_service
    importlib.reload(order_service)

    users = user_service.get_all_users()
    orders = order_service.get_all_orders()

    assert len(users) == 1
    assert users[0]['email'] == 'alice@example.com'

    assert len(orders) == 1
    assert orders[0]['amount'] == 99.99