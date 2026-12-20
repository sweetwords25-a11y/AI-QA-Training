from validation import validate_name, validate_age, validate_email, validate_phone

customer = {
    "name": "David",
    "email": "david@gmail.com",
    "age": 0,
    "phone": "017123456"
}


if validate_name(customer["name"]):
    print("valid name")
else:
    print("invalid name")

if validate_email(customer["email"]):
    print("valid email")
else:
    print("invalid email")

if validate_age(customer["age"]):
    print("valid age")
else:
    print("invalid age")

if validate_phone(customer["phone"]):
    print("valid phone")
else:
    print("invalid phone")