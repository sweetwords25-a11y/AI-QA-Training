import requests

def test_user_api(user_id, expected_status):

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    response = requests.get(url)

    print("Testing User:", user_id)

    # Validate status code
    assert response.status_code == expected_status, \
        f"Expected {expected_status}, got {response.status_code}"

    # Validate response data
    if expected_status == 200:

        data = response.json()

        assert data["id"] == user_id
        assert data["name"] != ""
        assert data["email"] != ""

    print("TEST PASSED")


# Run API tests
test_user_api(1, 200)
test_user_api(2, 200)
test_user_api(3, 200)
test_user_api(9999, 404)