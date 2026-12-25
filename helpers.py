import random
import string

import requests
import allure

from urls import COURIER_ENDPOINT


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def make_order_payload(color):
    payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": "4",
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-30",
        "comment": "Saske, come back to Konoha",
    }
    payload["color"] = color
    return payload


@allure.step("Регистрация нового курьера")
def register_new_courier_and_return_login_password():
    login_pass = [
        generate_random_string(10),
        generate_random_string(10),
        generate_random_string(10),
    ]
    response = requests.post(COURIER_ENDPOINT, data={
        "login": login_pass[0],
        "password": login_pass[1],
        "firstName": login_pass[2],
    })
    if response.status_code == 201:
        return login_pass
