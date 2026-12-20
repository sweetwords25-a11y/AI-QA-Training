#exerise 1
name1 = "  alex smith  "
email = " ALEX@GMAIL.COM "

clean_name = name1.strip().upper()
clean_email = email.lower()

print(clean_name)
print(clean_email)

#Exercise 2 – Write validation functions


customers = [
    {"name": " John ", "email": "JOHN@GMAIL.COM", "phone": "017-123-456"},
    {"name": "   ", "email": "invalidemail", "phone": ""},
    {"name": "Sarah", "email": "sarah@yahoo.com", "phone": "030-456-789"},
    {"name": "", "email": "test@", "phone": "123"},
]


def validate_name(name):

    return name.strip() != ""

def validate_email(email):
    email = email.strip()

    if "@" not in email:
        return False
    if "." not in email.split("@")[-1]:
        return False
    return True

def validate_phone(phone):
    return phone.strip() != ""

print ("----------------------")
for customer in customers:

    print("valid customer name", customer["name"])


#Exercise 3 – QA automation challenge

customers = [
    {"name": "David", "email": "david@gmail.com", "phone": "123456"},
    {"name": "", "email": "john@gmail.com", "phone": "456789"},
    {"name": "Sarah", "email": "invalidemail", "phone": "123456"},
    {"name": "Alex", "email": "alex@yahoo.com", "phone": ""},
    {"name": "Mike", "email": "mike@gmail.com", "phone": "987654"}
]

def val_name(name):
    return name.strip() != ""

def val_email(email):

    email= email.strip()
    if "@" not in email:
        return False
    if "." not in email.split("@")[-1]:
        return False
    return True
def val_phone(phone):
    return phone.strip() != ""

#Count passed customers.
pass_count = 0
fail_count = 0

for customer in customers:
    vali_name = val_name(customer["name"])
    vali_email = val_email(customer["email"])
    vali_phone = val_phone(customer["phone"])

    if vali_name and vali_email and vali_phone:
        print ("valid customer")
        pass_count += 1
    else:
        print("invalid customer")
        fail_count += 1

print("=================")

print("total", len(customers))
print("pass customer", pass_count)
print("fail customer", fail_count)

  

