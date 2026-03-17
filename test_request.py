# Поляков Станислав, 39-я когорта (переведён на гибкий график) — Финальный проект. Инженер по тестированию (расширенный)
import data
import sender_stand_request

# Автотест

def test_get_order_track_response():
    # 1. Создание заказа:
    response = sender_stand_request.post_new_order(data.create_order)
    # 2. Сохранение трека заказа:
    track_number = response.json()['track']
    # 3. Выполнение запроса на получение заказа по треку заказа:
    response = sender_stand_request.get_order_track(track_number)
    # 4. Выполнение проверки, что код ответа равен 200:
    assert response.status_code == 200
