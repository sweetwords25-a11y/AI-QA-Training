import json

product_json = '{"name": "Watch", "price": 150}'

product = json.loads(product_json)

print(product)
print(product["name"])
print(product["price"])