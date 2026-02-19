import requests
from curl import URL
import allure

class CourierMethods:
    @staticmethod
    @allure.step("Создание курьера")
    def register_new_courier(courier_data: dict):
        return requests.post(URL.COURIER_ENDPOINT, json=courier_data)
     
   