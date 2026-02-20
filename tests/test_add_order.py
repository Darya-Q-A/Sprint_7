import pytest
from api_methods.add_order_methods import AddOrderMethods
from api_methods.cancel_order_methods import CancelOrderMethods
from helper import OrderDataGenerator
import allure


class TestCreateOrder:

    @allure.title("Создание заказа с разными цветами")
    @allure.description("Параметризованный тест проверяет возможность выбора цвета самоката") 
    @pytest.mark.parametrize("colors", [
        ["BLACK"],           # только чёрный
        ["GREY"],            # только серый
        ["BLACK", "GREY"],   # оба цвета
        []                   # без цвета
    ])
    def test_create_order(self, colors):
        order_data = OrderDataGenerator.generate_order_body(colors)
        response = AddOrderMethods.creating_an_order(order_data)

        assert response.status_code == 201, f"Ожидался код 201, но получен {response.status_code}"
        assert "track" in response.json(), f"Ожидался ответ с track, но получен {response.json()}"

        order_track = response.json()["track"]
        
        CancelOrderMethods.cancel_order(order_track)
