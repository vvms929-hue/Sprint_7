import allure
import pytest

from helpers import create_order


class TestCreateOrder:

    @allure.title("Заказ создаётся, цвет: {color}")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], None])
    def test_create_order_different_colors_returns_track(
        self, order_data, order_tracks, color
    ):
        if color is not None:
            order_data["color"] = color
        response = create_order(order_data)
        order_tracks.append(response.json().get("track"))

        assert response.status_code == 201
        assert isinstance(response.json()["track"], int)
