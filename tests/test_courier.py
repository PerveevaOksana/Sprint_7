import allure
import pytest

from api import create_courier, login_courier, request_nonexistent_endpoint
from helpers import generate_random_string


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, courier_cleanup):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        response = create_courier(payload)
        courier_cleanup(payload["login"], payload["password"])
        assert response.status_code == 201, response.text
        assert response.json()["ok"] is True


    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_courier_duplicate_login(self, courier_cleanup):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        create_courier(payload)
        courier_cleanup(payload["login"], payload["password"])
        duplicate_response = create_courier(payload)
        assert duplicate_response.status_code == 409, duplicate_response.text
        assert duplicate_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."



    @allure.title("Создание курьера без обязательных полей: {missing_fields}")
    @pytest.mark.parametrize("missing_fields", [["login"], ["password"], ["login", "password"]])
    def test_create_courier_without_required_fields(self, missing_fields):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        for field in missing_fields:
            payload.pop(field)
        response = create_courier(payload)
        assert response.status_code == 400, response.text
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"


class TestLoginCourier:

    @allure.title("Курьер может авторизоваться с корректными данными")
    def test_login_success(self, registered_courier):
        response = login_courier(registered_courier)
        assert response.status_code == 200, response.text
        assert "id" in response.json()


    @allure.title("Авторизация без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_without_required_field(self, registered_courier, missing_field):
        payload = dict(registered_courier)
        payload.pop(missing_field)
        response = login_courier(payload)
        assert response.status_code == 400, response.text
        assert response.json()["message"] == "Недостаточно данных для входа"


    @allure.title("Авторизация с неверным паролем")
    def test_login_wrong_password(self, registered_courier):
        payload = {"login": registered_courier["login"], "password": "wrong_password"}
        response = login_courier(payload)
        assert response.status_code == 404, response.text
        assert response.json()["message"] == "Учетная запись не найдена"


    @allure.title("Авторизация несуществующего пользователя")
    def test_login_nonexistent_user(self):
        payload = {"login": "nonexistent_user_12345", "password": "some_password"}
        response = login_courier(payload)
        assert response.status_code == 404, response.text
        assert response.json()["message"] == "Учетная запись не найдена"


class TestNonexistentEndpoint:

    @allure.title("Запрос к несуществующей ручке возвращает 404")
    def test_nonexistent_endpoint(self):
        response = request_nonexistent_endpoint()
        assert response.status_code == 404, response.text
