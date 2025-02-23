import pytest

def test_create_notification(client):
    response = client.post("/notifications/", json={
        "offset": 30,
    })
    assert response.status_code == 200
    assert response.json()["offset"] == 30

def test_get_notifications(client):
    create_response = client.post("/notifications/", json={
         "offset": 60,
    })
    
    response = client.get("/notifications/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_get_notification(client):
 
    create_response = client.post("/notifications/", json={
       "offset": 90,
    })
    notification_id = create_response.json()["id"]
    
    response = client.get(f"/notifications/{notification_id}")
    assert response.status_code == 200
    assert response.json()["id"] == notification_id
    assert response.json()["offset"] == 90

def test_get_notification_not_found(client):
    response = client.get("/notifications/999999") 
    assert response.status_code == 404
    assert response.json()["detail"] == "Notification not found"

def test_delete_notification(client):
    create_response = client.post("/notifications/", json={
           "offset": 120,
    })
    notification_id = create_response.json()["id"]
    
    delete_response = client.delete(f"/notifications/{notification_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Notification deleted"
    
    get_response = client.get(f"/notifications/{notification_id}")
    assert get_response.status_code == 404

def test_delete_notification_not_found(client):
    response = client.delete("/notifications/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Notification not found"