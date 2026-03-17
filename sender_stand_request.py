# Поляков Станислав, 39-я когорта (переведён на гибкий график) — Финальный проект. Инженер по тестированию (расширенный)
import configuration
import data
import requests

# 1. Выполнить запрос на создание заказа.
def post_new_order(create_order):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_ORDER,
                         json=create_order,
                         headers=data.headers)

# 2. Выполнить запрос на получение заказа по треку заказа.
def get_order_track(track_order):
    return requests.get(configuration.URL_SERVICE + configuration.GET_TRACK_ORDER,
                        params={"t": track_order})