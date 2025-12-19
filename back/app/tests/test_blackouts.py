import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.main import app  
from app.db.models import Blackout
from app.schemas.blackout_schema import BlackoutCreate
from app.repository.meter_repo import create_meter
from app.db.database import SessionLocal

client = TestClient(app)

@pytest.fixture()
def db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def test_meter(db: Session):
    meter = create_meter(db, serial_number="TEST123", address="Test Address")
    return meter

def test_create_blackout(test_meter):
    start = datetime.now()
    end = start + timedelta(hours=2)

    payload = {
        "meter_id": test_meter.id,
        "start_time": start.isoformat(),
        "end_time": end.isoformat()
    }

    response = client.post("/blackouts/create", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["meter_id"] == test_meter.id
    assert "id" in data

def test_get_blackouts(test_meter):
    response = client.get(f"/blackouts/{test_meter.id}")
    assert response.status_code in [200, 404]

def test_get_today_blackouts(test_meter):
    response = client.get(f"/blackouts/today/{test_meter.id}")
    assert response.status_code in [200, 404]

def test_delete_blackout(test_meter):
    start = datetime.now()
    end = start + timedelta(hours=1)
    payload = {
        "meter_id": test_meter.id,
        "start_time": start.isoformat(),
        "end_time": end.isoformat()
    }
    create_response = client.post("/blackouts/create", json=payload)
    blackout_id = create_response.json()["id"]

    delete_response = client.delete(f"/blackouts/{blackout_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["id"] == blackout_id
