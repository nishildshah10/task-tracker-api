from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_and_get_leaves():
    response = client.post("/leaves", json={
        "request_id": 1,
        "employee_name": "Rahul",
        "leave_type": "Sick",
        "days": 2
    })
    assert response.status_code == 200
    assert response.json()["employee_name"] == "Rahul"

    get_res = client.get("/leaves")
    assert get_res.status_code == 200
