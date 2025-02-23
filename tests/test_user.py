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

def test_get_user(client):
    create_response = client.post("/users/", json={
        "name": "testuser",
        "password": "securepassword"
    })
    user_id = create_response.json()["id"]
    
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id
    assert response.json()["name"] == "testuser"

def test_get_user_not_found(client):
    response = client.get("/users/999999") 
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

def test_delete_user(client):
    create_response = client.post("/users/", json={
        "name": "testuser",
        "password": "securepassword"
    })
    user_id = create_response.json()["id"]
    
    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "User deleted"
    
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

def test_delete_user_not_found(client):
    response = client.delete("/users/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"