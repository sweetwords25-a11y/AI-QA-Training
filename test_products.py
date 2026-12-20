from products import validate_product

def test_valid_product():
    product = {"name": "Watch", "price": 100, "qty": 5}
    assert validate_product(product) == "Valid Product"


def test_invalid_product():
    product = {"name": "Bag", "price": 200, "qty": 0}
    assert validate_product(product) == "Invalid Product"


def test_empty_product_name():
    product = {"name": "", "price": 100, "qty": 5}
    assert validate_product(product) == "Invalid Product"