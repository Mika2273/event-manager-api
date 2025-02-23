import pytest

@pytest.fixture()
def setup_data(client):
    # Create users
    user1 = client.post("/users/", json={
        "name": "testuser1",
        "password": "password1"
    })
    user2 = client.post("/users/", json={
        "name": "testuser2",
        "password": "password2"
    })
    user_ids = [user1.json()["id"], user2.json()["id"]]
    print(user_ids)

    # Create notifications
    notification1 = client.post("/notifications/", json={
        "offset": 10,
    })
    notification2 = client.post("/notifications/", json={
        "offset": 20,
    })
    notification_ids = [notification1.json()["id"], notification2.json()["id"]]

    return {
        "user_ids": user_ids,
        "notification_ids": notification_ids
    }

def test_create_event(client, setup_data):
    response = client.post("/events/", json={
        "name": "Event1",
        "date": "2025-02-21",
        "time": "12:30:00",
        "user_ids": setup_data["user_ids"],
        "notification_ids": setup_data["notification_ids"]
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Event1"
    assert response.json()["date"] == "2025-02-21"
    assert response.json()["time"] == "12:30:00"

def test_get_events(client, setup_data):
    create_response = client.post("/events/", json={
        "name": "Event2",
        "date": "2025-02-21",
        "time": "12:30:00",
        "user_ids": setup_data["user_ids"],
        "notification_ids": setup_data["notification_ids"]
    })
    
    response = client.get("/events/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_get_event(client, setup_data):
    create_response = client.post("/events/", json={
        "name": "Event3",
        "date": "2025-02-21",
        "time": "12:30:00",
        "user_ids": setup_data["user_ids"],
        "notification_ids": setup_data["notification_ids"]
    })
    event_id = create_response.json()["id"]
    
    response = client.get(f"/events/{event_id}")
    assert response.status_code == 200
    assert response.json()["id"] == event_id
    assert response.json()["name"] == "Event3"

def test_get_event_not_found(client):
    response = client.get("/events/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Event not found"

def test_delete_event(client,setup_data):
    create_response = client.post("/events/", json={
        "name": "Event4",
        "date": "2025-02-21",
        "time": "12:30:00",
        "user_ids": setup_data["user_ids"],
        "notification_ids": setup_data["notification_ids"]
    })
    event_id = create_response.json()["id"]
    
    delete_response = client.delete(f"/events/{event_id}")
    assert delete_response.status_code == 200
    
    get_response = client.get(f"/events/{event_id}")
    assert get_response.status_code == 404

def test_delete_event_not_found(client):
    response = client.delete("/events/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Event not found"