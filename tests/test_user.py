import pytest

def test_create_user(client):
    response = client.post("/users/", json={
        "name": "testuser",
        "password": "securepassword"
    })
    assert response.status_code == 201
    assert response.json()["name"] == "testuser"

def test_get_users(client):
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)