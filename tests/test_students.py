import json
import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["TESTING"] = True

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_create_student(client):
    res = client.post("/students", json={
        "name": "Sam",
        "email": "sam@test.com"
    })
    assert res.status_code == 201

def test_get_students(client):
    client.post("/students", json={"name": "A", "email": "a@test.com"})
    res = client.get("/students")
    assert res.status_code == 200
    assert len(res.get_json()) == 1

def test_update_student(client):
    res = client.post("/students", json={"name": "B", "email": "b@test.com"})
    student_id = res.get_json()["id"]

    res = client.put(f"/students/{student_id}", json={"name": "Updated"})
    assert res.get_json()["name"] == "Updated"

def test_delete_student(client):
    res = client.post("/students", json={"name": "C", "email": "c@test.com"})
    student_id = res.get_json()["id"]

    res = client.delete(f"/students/{student_id}")
    assert res.status_code == 200
