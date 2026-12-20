#excerise 1
def check_stock(quantity):
    if quantity > 0:
        print("In Stock")
    else:
        print("Out of Stock")

check_stock(10)
check_stock(0)
check_stock(-2)


#excerise 2

def calculate_discount(price, discount):
    discount_price = (price * discount) / 100
    final_price = price - discount
    return final_price

print(calculate_discount(200, 20))

#exerice 3

products = [
    {"name": "Watch", "price": 100, "qty": 5},
    {"name": "Bag", "price": 200, "qty": 0},
    {"name": "Shoes", "price": 300, "qty": 2},
    {"name": "", "price": 400, "qty": 10},
    {"name": "Phone", "price": 0, "qty": 3}
]

def validate_product(product):
    
        if product ["name"] != "" and product ["price"] > 0 and product["qty"] > 0 :
            return "Valid Product"  
        else:
            return "inValid Product"

for product in products:
     print ((product["name"]), ":" , validate_product(product)) 
