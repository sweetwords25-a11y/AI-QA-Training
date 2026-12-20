#exerice 1

price = 100
qty = 0


try:
    total = price / qty
    print(total)
except ZeroDivisionError:
    print("invalid qty")
finally:
    print("Test completed")

#exerice 2
print("-------------------------")

user_age = "abc"

try:
    age = int(user_age)
    print(age)
except ValueError:
    print("wrong age")
finally:
    print("Test completed")
#exerice 3
print("----------#exerice 3---------------")
import json
try:
    with open("customer.json", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("Customer file not found")

finally:
    print("Test completed")

 #exerice 4
print("----------#exerice 4---------------")   

products = [
    {"name": "Watch", "price": 150, "qty": 5},
    {"name": "Bag", "price": 0, "qty": 3},
    {"name": "Shoes", "price": 300, "qty": 0},
    {"name": "Laptop", "qty": 4},
    {"name": "", "price": 100, "qty": 2},
    {"name": "Mobile", "price": 500, "qty": 2}
]


def validate_product(product):
    
    try:
        name = product["name"]
        price = product["price"]
        qty = product["qty"]
    
        if name == "":
            return"invalid product"
        if price <= 0 :
            return "invali product"
        if qty < 0:
            return "invalid product"
        
        return "valid product"

    except KeyError as error:
        print ("Missing product information", error)
        return error


valid_pro = 0
invalid_pro = 0

for product in products:

    result = validate_product(product)

    if result == "valid product":
        valid_pro += 1

    if result == "invalid product":
        invalid_pro += 1
print("valid product", valid_pro)
print("invalid product", invalid_pro)

print("-------- final result --------")
print("final rsult: ", result)