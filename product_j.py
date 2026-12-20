import json

with open("products_json", "r") as file:
    products = json.load(file)



count = 0

for product in products:

    print(product["name"])
    print(product["price"])

    # Complete the condition here
    if product["qty"] > 0:
        count += 1

print("Products with available quantity:", count)
