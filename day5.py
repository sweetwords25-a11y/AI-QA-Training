#excerise 1
products = [
    {"name": "Watch", "price": 100, "qty": 5},
    {"name": "Bag", "price": 200, "qty": 10},
    {"name": "Shoes", "price": 300, "qty": 2},
    {"name": "cloths", "price": 400, "qty": 10},
    {"name": "Mobile", "price": 4, "qty": 2}
]

print(products[0]["name"])
print(products[4]["name"])
products.append({"name": "toys", "price": 100, "qty": 5},)
products.remove(next(product for product in products if product["name"] == "Bag"))
print(products)

#excerise 2

products = [
    {"name": "Laptop", "price": 800, "qty": 9},
]
print(products)
products[0]["price"] = 900
print(products)

#excerise 3

products = [
    {"name": "Watch", "price": 100, "qty": 5},
    {"name": "Bag", "price": 200, "qty": 0},
    {"name": "Shoes", "price": 300, "qty": 2}
]
for product in products:
    print(product["name"], product["qty"])


#excerise 4

product = [
    {"name": "Watch", "price": 100, "qty": 5},
    {"name": "Bag", "price": 200, "qty": 0},
    {"name": "Shoes", "price": 300, "qty": 2},
    {"name": "", "price": 400, "qty": 10},
    {"name": "Mobile", "price": 0, "qty": 2}
]

def validate_product(product):
    if product["name"] != "" and product["price"] > 0 and product["qty"] > 0:
        return "Valid Product"
    else:
        return "Invalid Product"

for product in product:
    print (validate_product(product))


#excerise 5

product = [
    {"name": "Watch", "price": 150, "qty": 5},
    {"name": "Bag", "price": 0, "qty": 3},
    {"name": "Shoes", "price": 250, "qty": 0},
    {"name": "", "price": 100, "qty": 2},
    {"name": "Laptop", "price": 900, "qty": 4}
]

def validate_product(product):
    if product["name"] != "" and product["price"] > 0 and product["qty"] > 0:
        return "Valid Product"
           
    else:
       return "Invalid Product"
count_valid = 0
count_invalid = 0

for product in product:
    result = validate_product(product)
    print(product["name"], ":" , result)

    if result == "Valid Product":
        count_valid += 1
    else:
        count_invalid += 1

print ("total valid product :", count_valid )
print ("total inalid product :", count_invalid )