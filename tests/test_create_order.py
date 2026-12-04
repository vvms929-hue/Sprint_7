import allure
import pytest

from data import (
    ORDER_DATA_BLACK,
    ORDER_DATA_BLACK_AND_GREY,
    ORDER_DATA_GREY,
    ORDER_DATA_WITHOUT_COLOR,
)
from helpers import create_order


class TestCreateOrder:

    @allure.title("Заказ создаётся, цвет: {color}")
    @pytest.mark.parametrize(
        "color, order_data",
        [
            ("чёрный", ORDER_DATA_BLACK),
            ("серый", ORDER_DATA_GREY),
            ("чёрный и серый", ORDER_DATA_BLACK_AND_GREY),
            ("без цвета", ORDER_DATA_WITHOUT_COLOR),
        ],
    )
    def test_create_order_different_colors_returns_track(
        self, order_tracks, color, order_data
    ):
        response = create_order(order_data)
        order_tracks.append(response.json().get("track"))

        assert response.status_code == 201
        assert isinstance(response.json()["track"], int)
