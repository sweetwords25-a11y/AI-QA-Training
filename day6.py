customers = [
    {"name": " John ", "email": "JOHN@GMAIL.COM", "phone": "017-123-456"},
    {"name": "   ", "email": "invalidemail", "phone": ""},
    {"name": "Sarah", "email": "sarah@yahoo.com", "phone": "030-456-789"},
    {"name": "", "email": "test@", "phone": "123"},
    {"name": "David", "email": "DAVID@GMAIL.COM", "phone": "017-999-888"}
]

def validate_customer(customer):


    customer_name = customer["name"].strip()
    email_ad = customer["email"].strip().lower()
    phone = customer["phone"].strip()   

    if customer_name != "" and "@" in email_ad and "." in email_ad and phone != "":
        return "valid customer"
    else:
        return "invvalid customer"

valid_customer = 0
invalid_customer = 0
    
for customer in customers:
    result = validate_customer(customer)
    print(customer["name"].strip(), ":", result)

    if result == "valid customer":
        valid_customer += 1
    else:
        invalid_customer += 1

print("total valid customer", ":" , valid_customer)
print("total invalid customer", ":" , invalid_customer)


    




