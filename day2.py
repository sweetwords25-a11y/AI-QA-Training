product_name = "Rolex Watch"
product_price = 2500
product_quantity = 5

if product_name != "":
    print("passed")
else:
    print("failed")

if product_price > 0:
    print("passed")
else:
    print("failed")

if product_quantity > 0:
    print("passed")
else:
    print("failed")



gift_cart_qty = 4

if gift_cart_qty <= 0:
    print("Invalid quantity")
elif gift_cart_qty > 4:
    print("Maximum allowed quantity is 4")
else:
    print("Quantity is valid")


payment_method = "paypal"

if payment_method == "credit card" or payment_method == "paypal":
    print("passed")
else:
    print("failed")

payment_method = "credit card"

if payment_method == "credit card" or payment_method == "paypal":
    print("passed")
else:
    print("failed")

payment_method = "bitcoin"

if payment_method == "credit card" or payment_method == "paypal":
    print("passed")
else:
    print("failed")


cart_qty = 2
payment_meth = "paypal"
cart_total = 200

if cart_qty > 0 and (payment_meth == "paypal" or payment_meth == "credit card") and cart_total > 0:
    print("passed")
else:
    print("failed")
          
