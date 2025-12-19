import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.database import SessionLocal
from app.db.models import User, Meter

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
    user = User(email="meter@test.com", hashed_password="hashed", first_name="Jane", last_name="Smith")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def test_create_meter(db):
    payload = {
        "serial_number": "TEST-123456",
        "address": "123 Energy Street",
        "has_solar_panel": True
    }
    response = client.post("/meters/create", json=payload)
    assert response.status_code == 200
    assert response.json()["serial_number"] == "TEST-123456"
    assert response.json()["has_solar_panel"] is True

def test_get_meter_by_id(db):
    meter_payload = {
        "serial_number": "LOOKUP-789",
        "address": "Somewhere",
        "has_solar_panel": False
    }
    create_resp = client.post("/meters/create", json=meter_payload)
    meter_id = create_resp.json()["id"]

    response = client.get(f"/meters/{meter_id}")
    assert response.status_code == 200
    assert response.json()["serial_number"] == "LOOKUP-789"

def test_update_solar_panel(db):
    meter_payload = {
        "serial_number": "SOLAR-999",
        "address": "Panel St.",
        "has_solar_panel": False
    }
    create_resp = client.post("/meters/create", json=meter_payload)
    meter_id = create_resp.json()["id"]

    update_payload = {"has_solar_panel": True}
    patch_resp = client.patch(f"/meters/{meter_id}/solar-panel", json=update_payload)
    assert patch_resp.status_code == 200
    assert patch_resp.json()["has_solar_panel"] is True

def test_emergency_shutdown_toggle(db):

    meter_payload = {
        "serial_number": "EMERGENCY-1",
        "address": "Shutdown Blvd",
        "has_solar_panel": False
    }
    create_resp = client.post("/meters/create", json=meter_payload)
    meter_id = create_resp.json()["id"]

    off_resp = client.patch(f"/meters/meters/{meter_id}/emergency-off")
    assert off_resp.status_code == 200
    assert off_resp.json()["status"] == "OFF"

    on_resp = client.patch(f"/meters/meters/{meter_id}/emergency-on")
    assert on_resp.status_code == 200
    assert on_resp.json()["status"] == "ON"
