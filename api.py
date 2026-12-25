import requests
import allure

from urls import (
    COURIER_ENDPOINT,
    COURIER_LOGIN_ENDPOINT,
    NONEXISTENT_ENDPOINT,
    ORDERS_ENDPOINT,
)


@allure.step("Создание курьера")
def create_courier(payload):
    return requests.post(COURIER_ENDPOINT, data=payload)


@allure.step("Создание заказа")
def create_order(payload):
    return requests.post(ORDERS_ENDPOINT, json=payload)


@allure.step("Логин курьера")
def login_courier(payload):
    return requests.post(COURIER_LOGIN_ENDPOINT, data=payload)


@allure.step("Получение списка заказов")
def get_orders_list():
    return requests.get(ORDERS_ENDPOINT)


@allure.step("Удаление курьера с id={courier_id}")
def delete_courier(courier_id):
    return requests.delete(f"{COURIER_ENDPOINT}/{courier_id}")


@allure.step("Запрос к несуществующей ручке")
def request_nonexistent_endpoint():
    return requests.get(NONEXISTENT_ENDPOINT)
