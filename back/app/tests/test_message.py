import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.database import SessionLocal
from app.db.models import User, Meter
from datetime import datetime

client = TestClient(app)

@pytest.fixture()
def db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def test_user(db):
    user = User(email="test@msg.com", hashed_password="hashed", first_name="John", last_name="Doe")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def test_create_message(test_user):
    payload = {
        "user_id": test_user.id,
        "text": "Test notification message",
        "timestamp": datetime.utcnow().isoformat(),
        "level": "info"
    }
    response = client.post("/messages/create", json=payload)
    assert response.status_code == 200
    assert response.json()["user_id"] == test_user.id
    assert response.json()["text"] == "Test notification message"
    assert response.json()["level"] == "info"

def test_get_user_messages(test_user):
    response = client.get(f"/messages/user/{test_user.id}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_delete_message_by_id(test_user):
    payload = {
        "user_id": test_user.id,
        "text": "Message to delete",
        "timestamp": datetime.utcnow().isoformat(),
        "level": "warning"
    }
    create_resp = client.post("/messages/create", json=payload)
    assert create_resp.status_code == 200
    message_id = create_resp.json()["id"]

    delete_resp = client.delete(f"/messages/{message_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json()["id"] == message_id

    not_found_resp = client.delete(f"/messages/{message_id}")
    assert not_found_resp.status_code == 404
