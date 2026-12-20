def validate_name(name):
    if name.strip() == "":
        return False
    return True

def validate_email(email):
    if "@" not in email:
        return False
    if "." not in email.split("@")[-1]:
        return False
    return True

def validate_age(age):
    if age > 0:
        return True
    return False

def validate_phone(phone):
    if phone == "":
        return False
    return True


