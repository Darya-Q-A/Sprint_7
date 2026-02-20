import requests
from curl import URL
import allure

class ListOrderMethods:
    @staticmethod
    @allure.step("Получить список заказов")
    def display_a_list_of_orders():
        return requests.get(URL.ORDER_ENDPOINT)