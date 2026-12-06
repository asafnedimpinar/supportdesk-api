def sample_ticket():
    return {
        "title": "Laptop cannot connect to Wi-Fi",
        "description": "The office laptop cannot connect to the company wireless network.",
        "requester": "Alex",
        "category": "Network",
        "priority": "high",
    }


def test_create_and_get_ticket(client):
    response = client.post("/tickets/", json=sample_ticket())
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == sample_ticket()["title"]
    assert created["status"] == "open"

    detail = client.get(f"/tickets/{created['id']}")
    assert detail.status_code == 200
    assert detail.json()["requester"] == "Alex"


def test_filter_tickets_by_priority(client):
    client.post("/tickets/", json=sample_ticket())
    response = client.get("/tickets/?priority=high")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["priority"] == "high"


def test_update_ticket_status(client):
    created = client.post("/tickets/", json=sample_ticket()).json()
    response = client.patch(
        f"/tickets/{created['id']}", json={"status": "in_progress"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_delete_ticket(client):
    created = client.post("/tickets/", json=sample_ticket()).json()
    response = client.delete(f"/tickets/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/tickets/{created['id']}").status_code == 404


def test_missing_ticket_returns_404(client):
    response = client.get("/tickets/999")
    assert response.status_code == 404
