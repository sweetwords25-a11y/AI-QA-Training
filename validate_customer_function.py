def validate_customer(customer):

    if customer["name"].strip() == "":
        return False

    if "@" not in customer["email"]:
        return False

    if customer["age"] < 18:
        return False

    return True