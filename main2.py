from validation import validate_name, validate_age, validate_email, validate_phone

customers = [
    {"name": "John", "email": "john@gmail.com", "age": 25, "phone": "12345"},
    {"name": "", "email": "invalidemail", "age": 20, "phone": ""},
    {"name": "Sarah", "email": "sarah@yahoo.com", "age": 30, "phone": "67890"},
    {"name": "Alex", "email": "alexgmail.com", "age": -5, "phone": ""}
]

#valid customer count

pass_customer = 0
fail_customer = 0

for customer in customers:
    valid_name = validate_name(customer["name"])
    valid_age = validate_age(customer["age"])
    valid_email = validate_email(customer["email"])
    valid_phone = validate_phone(customer["phone"])

    if valid_name and valid_age and valid_email and valid_phone:
        print("valid customer")
        pass_customer += 1
    else:
        print("invalid customer")
        fail_customer += 1

print("------------")
print("total :" , len(customers))
print("valid customer :" , pass_customer)
print("invalid customer :" , fail_customer)