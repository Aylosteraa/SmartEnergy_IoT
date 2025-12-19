import pytest
from fastapi.testclient import TestClient
from datetime import datetime
from app.main import app
from app.db.database import SessionLocal
from app.db.models import Meter
from app.utils.local_memory_store import energy_memory_store, energy_today_store, energy_limit_store, emergency_shutdown_store

client = TestClient(app)

@pytest.fixture()
def db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def test_meter(db):
    meter = Meter(serial_number="ENERGY-TEST-1", address="Test Location")
    db.add(meter)
    db.commit()
    db.refresh(meter)
    return meter

def test_add_energy_record(test_meter):
    payload = {
        "meter_id": test_meter.id,
        "kwh": 1.5,
        "timestamp": datetime.now().isoformat()
    }
    response = client.post("/energy/add", json=payload)
    assert response.status_code == 200
    assert response.json()["meter_id"] == test_meter.id
    assert response.json()["kwh"] == 1.5

def test_get_total_energy_for_meter(test_meter):
    response = client.get(f"/energy/total/{test_meter.id}")
    assert response.status_code == 200
    assert "total_kWh" in response.json()

def test_increment_energy_normal(test_meter):
    meter_id = test_meter.id
    emergency_shutdown_store[meter_id] = 0
    energy_memory_store[meter_id] = 0.0
    energy_today_store[meter_id] = {datetime.now().date().isoformat(): 0.0}

    response = client.post(f"/energy/increment/{meter_id}")
    assert response.status_code == 200
    assert "total_kWh" in response.json()
    assert response.json()["total_kWh"] > 0

def test_increment_energy_shutdown(test_meter):
    meter_id = test_meter.id
    emergency_shutdown_store[meter_id] = 1
    energy_memory_store[meter_id] = 5.0

    response = client.post(f"/energy/increment/{meter_id}")
    assert response.status_code == 200
    assert response.json()["warning"] == "OFF"
    assert response.json()["total_kWh"] == 5.0

def test_save_energy_diff(test_meter):
    meter_id = test_meter.id
    energy_memory_store[meter_id] = 10.0

    response = client.post(f"/energy/save/{meter_id}")
    assert response.status_code == 200
    assert "status" in response.json()
    assert response.json()["status"] == "saved"
    assert "diff_kWh" in response.json()
