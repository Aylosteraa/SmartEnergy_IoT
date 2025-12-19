import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.database import SessionLocal
from app.db.models import User
from app.core import config
from jose import jwt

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
    user = User(
        email="authuser@test.com",
        hashed_password="hashedpass",
        first_name="Auth",
        last_name="User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_jwt_token(user):
    to_encode = {"sub": user.email}
    return jwt.encode(to_encode, config.SECRET_KEY, algorithm=config.ALGORITHM)

def test_read_current_user(test_user):
    token = create_jwt_token(test_user)

    response = client.get(
        "/users/data",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["email"] == test_user.email
    assert data["first_name"] == "Auth"
    assert data["last_name"] == "User"
