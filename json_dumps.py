
import json


product = {
    "name": "Mobile",
    "price": 500,
    "qty": 10,
    "available": True
}

product_dumps = json.dumps(product)

print(product_dumps)
print(type(product_dumps))

