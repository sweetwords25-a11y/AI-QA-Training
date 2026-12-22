import requests


def validate_product_api(product_id, expected_status):

    url = f"https://dummyjson.com/products/{product_id}"

    response = requests.get(url)
    print("testing product", product_id)

    # Validate status code
    assert response.status_code == expected_status, \
            f"Expected {expected_status}, got {response.status_code}"

    # Validate response data
    if expected_status == 200:

        data=response.json()

        assert data["id"] == product_id
        assert data["title"] != ""
        assert data["price"] > 0
    
    print("TEST PASSED")

validate_product_api(1,200)
validate_product_api(2,200)
validate_product_api(3,200)