def validate_product(product):

    if product["name"].strip() == "":
        return False

    if product["price"] <= 0:
        return False

    if product["qty"] <= 0:
        return False

    return True