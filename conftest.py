import pytest

from data import ORDER_DATA_WITHOUT_COLOR
from helpers import (
    cancel_order,
    create_courier,
    create_order,
    delete_courier,
    generate_courier_data,
)


@pytest.fixture
def courier_data():
    data = generate_courier_data()
    yield data
    delete_courier(data["login"], data["password"])


@pytest.fixture
def registered_courier(courier_data):
    create_courier(courier_data)
    return courier_data


@pytest.fixture
def order_tracks():
    tracks = []
    yield tracks
    for track in tracks:
        cancel_order(track)


@pytest.fixture
def created_order():
    track = create_order(ORDER_DATA_WITHOUT_COLOR).json()["track"]
    yield track
    cancel_order(track)
