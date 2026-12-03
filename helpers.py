import random
import string

import allure
import requests

from urls import CANCEL_ORDER_URL, COURIER_URL, LOGIN_URL, ORDERS_URL


def generate_random_string(length):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for i in range(length))


@allure.step("Генерируем логин, пароль и имя нового курьера")
def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


@allure.step("Отправляем запрос на создание курьера")
def create_courier(payload):
    return requests.post(COURIER_URL, json=payload)


@allure.step("Отправляем запрос на логин курьера")
def login_courier(payload):
    return requests.post(LOGIN_URL, json=payload)


@allure.step("Удаляем курьера {login}")
def delete_courier(login, password):
    response = login_courier({"login": login, "password": password})
    if response.status_code == 200:
        courier_id = response.json()["id"]
        requests.delete(f"{COURIER_URL}/{courier_id}")


@allure.step("Отправляем запрос на создание заказа")
def create_order(payload):
    return requests.post(ORDERS_URL, json=payload)


@allure.step("Получаем список заказов")
def get_orders_list():
    return requests.get(ORDERS_URL)


@allure.step("Отменяем заказ с трек-номером {track}")
def cancel_order(track):
    requests.put(CANCEL_ORDER_URL, params={"track": track})
