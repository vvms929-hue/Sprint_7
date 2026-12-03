import allure

from helpers import get_orders_list


class TestOrdersList:

    @allure.title("В теле ответа возвращается список заказов")
    def test_get_orders_list_without_params_returns_orders_list(self, created_order):
        response = get_orders_list()

        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)
        assert len(response.json()["orders"]) > 0
