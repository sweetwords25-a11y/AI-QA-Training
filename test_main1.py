
from test_validation import validate_product

def test_valid_product():

    product = {
        "name": "Watch",
        "price": 150,
        "qty": 5
    }

    assert validate_product(product) == True


def test_invalid_product_price():

    product = {
        "name": "Bag",
        "price": 0,
        "qty": 5
    }

    assert validate_product(product) == False


def test_invalid_product_quantity():

    product = {
        "name": "Shoes",
        "price": 250,
        "qty": 0
    }

    assert validate_product(product) == False