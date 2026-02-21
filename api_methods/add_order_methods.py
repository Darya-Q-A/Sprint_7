import requests
from curl import URL
import allure

class AddOrderMethods:
    @staticmethod
    @allure.step("Создание заказа")
    def creating_an_order(order_data: dict):
        return requests.post(URL.ORDER_ENDPOINT, json=order_data)
     
   