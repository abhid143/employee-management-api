from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

TOKEN = None

def get_token():
    global TOKEN
    if TOKEN:
        return TOKEN

    res = client.post("/api/v1/auth/login", json={
        "username": "admin",
        "password": "admin"
    })
    TOKEN = res.json()["access_token"]
    return TOKEN


def test_unauthorized_access():
    res = client.get("/api/v1/employees/")
    assert res.status_code == 401


def test_create_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    import time
    email = f"testuser_{int(time.time())}@gmail.com"

    res = client.post("/api/v1/employees/", json={
        "name": "Test User",
        "email": email,
        "department": "Engineering",
        "role": "Developer"
    }, headers=headers)

    assert res.status_code == 201


def test_duplicate_email():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    res = client.post("/api/v1/employees/", json={
        "name": "Test User 2",
        "email": "testuser@gmail.com",
        "department": "HR",
        "role": "Manager"
    }, headers=headers)

    assert res.status_code == 400


def test_list_employees():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    res = client.get("/api/v1/employees/", headers=headers)
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_get_single_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    # get first employee
    res = client.get("/api/v1/employees/", headers=headers)
    emp_id = res.json()[0]["id"]

    res2 = client.get(f"/api/v1/employees/{emp_id}", headers=headers)
    assert res2.status_code == 200


def test_update_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    res = client.get("/api/v1/employees/", headers=headers)
    emp_id = res.json()[0]["id"]

    res2 = client.put(f"/api/v1/employees/{emp_id}", json={
        "role": "Senior Developer"
    }, headers=headers)

    assert res2.status_code == 200


def test_delete_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    # create temp employee
    res = client.post("/api/v1/employees/", json={
        "name": "Temp User",
        "email": "tempuser@gmail.com",
        "department": "Sales",
        "role": "Analyst"
    }, headers=headers)

    emp_id = res.json()["id"]

    # delete
    del_res = client.delete(f"/api/v1/employees/{emp_id}", headers=headers)
    assert del_res.status_code == 204
