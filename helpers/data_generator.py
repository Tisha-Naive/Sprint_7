import random
import string

def random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

def new_courier():
    return {
        "login": random_string(),
        "password": random_string(),
        "firstName": random_string()
    }

def courier_login_only(login, password):
    return {
        "login": login,
        "password": password
    }

def order_payload(colors=None):
    payload = {
        "firstName": "Ivan",
        "lastName": "Petrov",
        "address": "Moscow, Kremlin",
        "metroStation": 4,
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-08-12",
        "comment": "Test order",
    }
    if colors:
        payload["color"] = colors
    return payload