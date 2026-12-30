import random
import string


def generate_salt(password):
    characters = string.ascii_letters + string.digits

    salt = ""

    for i in range(len(password)):
        salt += random.choice(characters)

    return salt


def generate_key(password_length, salt_length):
    key = []

    for i in range(password_length + salt_length):
        key.append(random.randint(0, 127))

    return tuple(key)