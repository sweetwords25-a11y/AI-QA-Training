def validate_product(product):
    if product["name"].strip() != "" and product["price"] > 0 and product["qty"] > 0:
        return "Valid Product"
    return "Invalid Product"