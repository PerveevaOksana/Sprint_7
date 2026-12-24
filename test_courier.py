import requests
import pytest
from helpers import register_new_courier_and_return_login_password

BASE_URL = "https://qa-scooter.education-services.ru/api/v1"


class TestCreateCourier:

    # фикстура: helper сам регистрирует курьера, после теста — удаляем
    @pytest.fixture
    def courier_data(self):
        login_pass = register_new_courier_and_return_login_password()
        yield login_pass
        # после теста логинимся, берём id и удаляем курьера
        login_response = requests.post(f"{BASE_URL}/courier/login", data={
            "login": login_pass[0],
            "password": login_pass[1]
        })
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{BASE_URL}/courier/{courier_id}")

    def test_create_courier_success(self, courier_data):
        login_pass = courier_data
        # helper возвращает данные только при успешной регистрации (код 201),
        # значит список заполнен логином, паролем и именем
        assert len(login_pass) == 3

    def test_create_courier_duplicate_login(self, courier_data):
        login_pass = courier_data
        # второй курьер с тем же логином не создаётся
        duplicate_response = requests.post(f"{BASE_URL}/courier", data={
            "login": login_pass[0],
            "password": login_pass[1],
            "firstName": login_pass[2]
        })
        assert duplicate_response.status_code == 409

    # в негативных тестах курьер не создаётся — удалять нечего
    def test_create_courier_without_password(self):
        payload = {"login": "login_no_password", "firstName": "Naruto"}
        response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 400

    def test_create_courier_only_first_name(self):
        payload = {"firstName": "Naruto"}
        response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 400


class TestLoginCourier:

    # фикстура: курьер создан helper'ом до теста, после теста — удаляем
    @pytest.fixture
    def registered_courier(self):
        login_pass = register_new_courier_and_return_login_password()
        yield {"login": login_pass[0], "password": login_pass[1]}
        login_response = requests.post(f"{BASE_URL}/courier/login", data={
            "login": login_pass[0],
            "password": login_pass[1]
        })
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{BASE_URL}/courier/{courier_id}")

    def test_login_courier_success(self, registered_courier):
        response = requests.post(f"{BASE_URL}/courier/login", data=registered_courier)
        assert response.status_code == 200
        assert "id" in response.json()

    def test_login_without_login(self):
        payload = {"password": "some_password"}
        response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 400

    def test_login_wrong_password(self, registered_courier):
        payload = {"login": registered_courier["login"], "password": "wrong_password"}
        response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 404

    def test_login_nonexistent_user(self):
        payload = {"login": "nonexistent_user_12345", "password": "some_password"}
        response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 404


# проверка несуществующей ручки — не относится к конкретной ручке, поэтому вне классов
def test_wrong_endpoint():
    response = requests.get(f"{BASE_URL}/nonexistent")
    assert response.status_code == 404
