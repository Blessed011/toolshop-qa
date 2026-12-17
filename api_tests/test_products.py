import requests

API = "https://api.practicesoftwaretesting.com"

def test_products_list_returns_200():
    response = requests.get(f"{API}/products", timeout=15)
    assert response.status_code == 200


def test_products_list_is_not_empty():
    data = requests.get(f"{API}/products", timeout=15).json()
    assert len(data["data"]) > 0


def test_each_product_has_name_and_positive_price():
    data = requests.get(f"{API}/products", timeout=15).json()
    for product in data["data"]:
        assert product["name"]
        assert product["price"] > 0


def test_product_by_id_matches_list():
    first = requests.get(f"{API}/products", timeout=15).json()["data"][0]
    response = requests.get(f"{API}/products/{first['id']}", timeout=15)
    assert response.status_code == 200
    assert response.json()["name"] == first["name"]
