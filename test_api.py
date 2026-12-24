import requests

def test_product_1():

    response = requests.get(
        "https://dummyjson.com/products/1"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["price"] > 0


def test_product_2():

    response = requests.get(
        "https://dummyjson.com/products/2"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 2
    assert data["price"] > 0


def test_product_3():

    response = requests.get(
        "https://dummyjson.com/products/3"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 3
    assert data["price"] > 0