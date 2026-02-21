import pytest
from api_methods.list_order_methods import ListOrderMethods
import allure

class TestListOrder:

    @allure.title("Проверка получения списка заказов")
    @allure.description("Тест проверяет, что в тело ответа возвращается список заказов")  
    def test_list_order(self):
        
        response = ListOrderMethods.display_a_list_of_orders()

        assert response.status_code == 200, f"Ожидался код 200, но получен {response.status_code}"
        assert "orders" in response.json(), f"Ожидался ответ с orders, но получен {response.json()}"