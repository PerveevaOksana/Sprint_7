import requests
import pytest

BASE_URL = "https://qa-scooter.education-services.ru/api/v1"


# базовое тело заказа
def make_order_payload(color):
    payload = {
        "firstName": "Наруто",
        "lastName": "Узумаки",
        "address": "ул. Конохи, 142",
        "metroStation": 4,
        "phone": "+7 999 999 99 99",
        "rentTime": 5,
        "deliveryDate": "2026-12-30",
        "comment": "Нинздую быстрее"
    }
    # цвет добавляем в тело только если он передан: пустой список = заказ без цвета
    if color is not None:
        payload["color"] = color
    return payload


class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors(self, color):
        payload = make_order_payload(color)
        response = requests.post(f"{BASE_URL}/orders", json=payload)
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_without_color_field(self):
        payload = make_order_payload(None)
        response = requests.post(f"{BASE_URL}/orders", json=payload)
        assert response.status_code == 201
        assert "track" in response.json()


class TestGetOrdersList:

    def test_get_orders_list(self):
        response = requests.get(f"{BASE_URL}/orders")
        assert response.status_code == 200
        orders = response.json()["orders"]
        assert isinstance(orders, list)
