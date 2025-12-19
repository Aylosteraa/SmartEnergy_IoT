import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.database import get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import models
from app.schemas.user_schema import UserCreate

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

# Тестові дані
test_email = "test@example.com"
test_password = "testpass123"
serial_number = "ABC123456"

def test_register_user():
    response = client.post("/auth/register", json={
        "email": test_email,
        "first_name": "Іван",
        "last_name": "Іванов",
        "password": test_password,
        "password_repeat": test_password,
        "serial_number": serial_number
    })
    assert response.status_code == 200
    json = response.json()
    assert "access_token" in json
    assert json["token_type"] == "bearer"


def test_register_existing_user():
    response = client.post("/auth/register", json={
        "email": test_email,
        "first_name": "Іван",
        "last_name": "Іванов",
        "password": test_password,
        "password_repeat": test_password,
        "serial_number": serial_number
    })
    assert response.status_code == 400 or response.status_code == 409


def test_login_success():
    response = client.post("/auth/login", data={
        "username": test_email,
        "password": test_password
    })
    assert response.status_code == 200
    json = response.json()
    assert "access_token" in json
    assert json["token_type"] == "bearer"


def test_login_failure():
    response = client.post("/auth/login", data={
        "username": test_email,
        "password": "wrongpassword"
    })
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"
