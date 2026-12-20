from validate_customer_function import validate_customer

def test_valid_customer():

    customer = {
        "name" : "jao",
        "age" : 18,
        "email" : "test@gmail.com"
    }

    assert validate_customer(customer) == True

def test_empty_name():
    customer = {
        "name" : "",
        "age" : 20,
        "email" : "test@gmail.com"
    }
    assert validate_customer(customer) == False

def test_invalid_email():
    customer = {
        "name" : "jao",
        "age" : 20,
        "email" : "testgmail.com"
    }
    assert validate_customer(customer) == False

def test_age_below():
    customer = {
        "name" : "jao",
        "age" : 10,
        "email" : "testgmail.com"
    }
    assert validate_customer(customer) == False

def test_age_above():
    customer = {
        "name" : "jao",
        "age" : 20,
        "email" : "testgmail.com"
    }
    assert validate_customer(customer) == False