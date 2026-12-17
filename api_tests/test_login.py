import requests

API = "https://api.practicesoftwaretesting.com"
EMAIL = "customer@practicesoftwaretesting.com"
PASSWORD = "welcome01"


def test_login_with_valid_credentials_returns_token():
    response = requests.post(
        f"{API}/users/login",
        json={"email": EMAIL, "password": PASSWORD},
        timeout=15,
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_with_wrong_password_returns_401():
    response = requests.post(
        f"{API}/users/login",
        json={"email": EMAIL, "password": "WrongPass!123"},
        timeout=15,
    )
    assert response.status_code == 401


def test_profile_without_token_returns_401():
    response = requests.get(f"{API}/users/me", timeout=15)
    assert response.status_code == 401
