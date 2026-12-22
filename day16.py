
import requests

user_ids = [1, 2, 3, 9999]

for user_id in user_ids:

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == user_id
    assert data["name"] != ""
    assert data["email"] != ""

    print(f"User {user_id}: TEST PASSED")
