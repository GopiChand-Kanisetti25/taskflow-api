from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=test_engine, autoflush=False)
Base.metadata.create_all(bind=test_engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def get_headers(email):
    client.post("/signup", json={"email": email, "password": "pass1234"})
    res = client.post("/login", data={"username": email, "password": "pass1234"})
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


def test_home():
    res = client.get("/")
    assert res.status_code == 200


def test_duplicate_signup():
    client.post("/signup", json={"email": "dup@test.com", "password": "pass1234"})
    res = client.post("/signup", json={"email": "dup@test.com", "password": "pass1234"})
    assert res.status_code == 400


def test_wrong_password():
    client.post("/signup", json={"email": "wp@test.com", "password": "pass1234"})
    res = client.post("/login", data={"username": "wp@test.com", "password": "wrong"})
    assert res.status_code == 401


def test_create_and_list_task():
    headers = get_headers("a@test.com")
    res = client.post("/tasks", json={"title": "Learn pytest"}, headers=headers)
    assert res.status_code == 200
    res = client.get("/tasks", headers=headers)
    assert len(res.json()) == 1


def test_user_cannot_see_other_users_task():
    headers_b = get_headers("b@test.com")
    client.post("/tasks", json={"title": "B task"}, headers=headers_b)
    headers_c = get_headers("c@test.com")
    res = client.get("/tasks", headers=headers_c)
    assert res.json() == []