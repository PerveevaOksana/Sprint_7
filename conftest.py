import pytest

from api import delete_courier, login_courier
from helpers import register_new_courier_and_return_login_password


@pytest.fixture
def courier_cleanup():
    """Запоминает курьеров, созданных внутри теста, и удаляет их после."""
    created = []

    def add_courier(login, password):
        created.append((login, password))

    yield add_courier

    for login, password in created:
        response = login_courier({"login": login, "password": password})
        courier_id = response.json().get("id")
        if courier_id:
            delete_courier(courier_id)


@pytest.fixture
def registered_courier():
    """Предусловие для тестов логина: курьер уже создан, после теста — удаляем."""
    login_pass = register_new_courier_and_return_login_password()
    yield {"login": login_pass[0], "password": login_pass[1]}
    response = login_courier({"login": login_pass[0], "password": login_pass[1]})
    courier_id = response.json().get("id")
    if courier_id:
        delete_courier(courier_id)
