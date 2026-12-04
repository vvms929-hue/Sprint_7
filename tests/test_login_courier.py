import allure
import pytest

from helpers import generate_courier_data, login_courier


class TestLoginCourier:

    @allure.title("Курьер может авторизоваться, в ответе есть id")
    def test_login_courier_valid_data_returns_id(self, registered_courier):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
        response = login_courier(payload)

        assert response.status_code == 200
        assert isinstance(response.json()["id"], int)

    @allure.title("Без поля {field} авторизоваться нельзя")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_empty_field_returns_error_400(
        self, registered_courier, field
    ):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
        payload[field] = ""
        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка, если неправильно указать {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_wrong_field_returns_error_404(
        self, registered_courier, field
    ):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
        payload[field] = "wrong" + payload[field]
        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при авторизации несуществующего курьера")
    def test_login_courier_nonexistent_user_returns_error_404(self):
        courier = generate_courier_data()
        payload = {"login": courier["login"], "password": courier["password"]}
        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
