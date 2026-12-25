import allure
import pytest

from api import create_order, get_orders_list
from helpers import make_order_payload


class TestCreateOrder:

    @allure.title("Заказ создаётся, цвет самоката: {color}")
    @pytest.mark.parametrize("color", [[], ["BLACK"], ["GREY"], ["BLACK", "GREY"]])
    def test_create_order_with_color(self, color):
        response = create_order(make_order_payload(color))
        assert response.status_code == 201, response.text
        assert "track" in response.json()


class TestOrdersList:

    @allure.title("В списке заказов есть заказы")
    def test_get_orders_list(self):
        response = get_orders_list()
        assert response.status_code == 200, response.text
        assert len(response.json()["orders"]) > 0
