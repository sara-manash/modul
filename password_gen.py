import random 
import string 
def generate_password(length=12):
    if length < 8:
        try:
            raise ValueError("Password length should be at least 8 simvol .")
        except ValueError as error:
            print(error)
            return None
    random.choice(string.ascii_uppercase)
    random.choice(string.digits)
    random.choice(string.punctuation)
    random.choice(string.ascii_lowercase)


    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length)) 
    return password
    try:
        raise ValueError("Password length should be at least 8 characters.")
    except ValueError as error:
        print(error)
        return None