import requests
import pytest


@pytest.mark.parametrize("product_id", [1, 2, 3,99999])

def test_product_api(product_id):

    response = requests.get(
        f"https://dummyjson.com/products/{product_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert data["title"] != ""
    assert data["price"] > 0


