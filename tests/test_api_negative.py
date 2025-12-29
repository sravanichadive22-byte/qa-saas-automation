import requests

BASE_URL = "https://app/api/v1"

def login(role="member"):
    return requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": f"{role}@test.com", "password": "pwd"}
    ).json()

def test_create_board_without_name():
    auth = login()
    res = requests.post(
        f"{BASE_URL}/boards",
        headers={"Authorization": f"Bearer {auth['token']}"},
        json={}
    )
    assert res.status_code == 400

def test_viewer_forbidden_create_board():
    auth = login("viewer")
    res = requests.post(
        f"{BASE_URL}/boards",
        headers={"Authorization": f"Bearer {auth['token']}"},
        json={"name": "Invalid"}
    )
    assert res.status_code == 403
