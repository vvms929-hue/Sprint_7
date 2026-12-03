import allure
import pytest

from helpers import create_courier


class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_valid_data_returns_ok_true(self, courier_data):
        response = create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_same_data_twice_returns_error_409(self, registered_courier):
        response = create_courier(registered_courier)

        assert response.status_code == 409
        assert (
            response.json()["message"]
            == "Этот логин уже используется. Попробуйте другой."
        )

    @allure.title("Нельзя создать курьера с логином, который уже есть")
    def test_create_courier_existing_login_returns_error_409(self, registered_courier):
        payload = {
            "login": registered_courier["login"],
            "password": "qwerty123",
            "firstName": "Пётр",
        }
        response = create_courier(payload)

        assert response.status_code == 409
        assert (
            response.json()["message"]
            == "Этот логин уже используется. Попробуйте другой."
        )

    @allure.title("Курьер не создаётся без обязательного поля {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_without_required_field_returns_error_400(
        self, courier_data, field
    ):
        payload = dict(courier_data)
        del payload[field]
        response = create_courier(payload)

        assert response.status_code == 400
        assert (
            response.json()["message"]
            == "Недостаточно данных для создания учетной записи"
        )
