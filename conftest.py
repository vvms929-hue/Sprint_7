import pytest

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
def order_data():
    return {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "Москва, ул. Ленина, 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 5,
        "deliveryDate": "2027-01-15",
        "comment": "Позвоните за час",
    }


@pytest.fixture
def order_tracks():
    tracks = []
    yield tracks
    for track in tracks:
        cancel_order(track)


@pytest.fixture
def created_order(order_data):
    track = create_order(order_data).json()["track"]
    yield track
    cancel_order(track)
