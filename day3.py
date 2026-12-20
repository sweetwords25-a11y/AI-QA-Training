
for number in range(1, 11):
    print(number)

# exercise 2

prices = [100, 250, 0, 500, -20, 750]

for price in prices:
    if price > 0:
        print("test passed")
    else: 
        print("failed")

# excercise 3

count = 1
while count < 6:
    print("attempt", count)
    count = count + 1 

# excerise 4

    prices = [100, 200, 300, 0, 500]

    for price in prices:
        if price <= 0 :
            print("invaild")
            break
        print ("product", price)

# excerise 5

products = [
    {"name": "watch", "prices": 100, "qty": 10},
    {"name": "bag", "prices": 200, "qty": 0},
    {"name": "shoes", "prices": 300, "qty": 2},
    {"name": "", "prices": 400, "qty": 10},
    {"name": "watch", "prices": 0, "qty": 2}
]

for product in products:

    if product["name"] == "" or product["prices"] <= 0 or product["qty"] <= 0:
        print("Test Failed:", product)
        continue

    print("Test Passed:", product)