import json

user_json = '{ "name": "Alex", "email": "alex@test.com", "age": 25, "active": true}'

user = json.loads(user_json)

print(user["name"])
print(user["email"])
print(user["active"])
print(type(user))


