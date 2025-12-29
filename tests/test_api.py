import requests

def test_tenant_isolation():
    login = requests.post(
        "https://app/api/v1/auth/login",
        json={"email": "member@test.com", "password": "pwd"}
    ).json()

    token = login["token"]
    tenant = login["tenantId"]

    res = requests.get(
        "https://app/api/v1/boards",
        headers={"Authorization": f"Bearer {token}"}
    )

    for board in res.json():
        assert board["tenantId"] == tenant
