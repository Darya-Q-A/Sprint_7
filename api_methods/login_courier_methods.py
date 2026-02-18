import requests
from curl import URL
import allure

class LoginCourierMethods:

    @staticmethod
    @allure.step("Авторизация курьера")
    def authorization_courier(courier_login: dict):
        return requests.post(URL.LOGIN_COURIER_ENDPOINT, json=courier_login)
     
