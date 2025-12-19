import pytest
from fastapi.testclient import TestClient
from app.main import app 
from datetime import datetime

client = TestClient(app)

METER_ID = 1  

@pytest.mark.parametrize("endpoint", [
    "/analytics/year",
    "/analytics/month",
    "/analytics/week",
    "/analytics/avg/year",
])
def test_analytics_chart_endpoints(endpoint):
    response = client.get(f"{endpoint}?meter_id={METER_ID}")
    assert response.status_code == 200
    assert "data" in response.json()


def test_avg_by_hour():
    response = client.get(f"/analytics/avg/hour?meter_id={METER_ID}")
    assert response.status_code == 200
    json = response.json()
    assert "data" in json
    assert "message" in json


def test_avg_day_of_week_last_year():
    response = client.get(f"/analytics/avg/day_of_week?meter_id={METER_ID}")
    assert response.status_code == 200
    json = response.json()
    assert "data" in json
    assert "message" in json


def test_forecast_energy():
    response = client.get(f"/analytics/forecast?meter_id={METER_ID}")
    assert response.status_code == 200
    json = response.json()
    assert "records" in json
    assert "today" in json
    assert "month_forecast" in json


@pytest.mark.parametrize("endpoint", [
    "/analytics/compare/year",
    "/analytics/compare/month",
    "/analytics/compare/week",
])
def test_compare_endpoints(endpoint):
    response = client.get(f"{endpoint}?meter_id={METER_ID}")
    assert response.status_code == 200
    json = response.json()
    assert "current" in json
    assert "previous" in json
