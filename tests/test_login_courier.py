import pytest
from helper import GenerateRandom
from api_methods.login_courier_methods import LoginCourierMethods
import allure
from unittest.mock import patch, Mock

SUCCESS_RESPONSE = {id: 12345} # id формируется после авторизации, куда мне его?
#MISSING_DATA_MSG = {"message":  "Недостаточно данных для входа"}
#ACCOUNT_NOT_FOUND_MSG = {"message": "Учетная запись не найдена"}

class TestLoginCourier:

    @allure.step("Тест авторизацию курьера")
    @patch('requests.post')  # Мокаем вызов requests.post
    def test_authorization_courier(self, mock_post):

        # Создаем мокнутый объект ответа
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = SUCCESS_RESPONSE
        mock_post.return_value = mock_response

        # Перед вызовом требуется зарегистрировать курьера, но т.к. он равен фиктивному,
        # Можем пропустить или замокать вызов register_new_courier,
        # но это не обязательно, если не тестируем регистрацию

        # Вызов авторизации
        courier_data = {"login": "test_login", "password": "test_pass"}
        response = LoginCourierMethods.authorization_courier(courier_data)

        # Проверки
        assert response.status_code == 200, f"Ожидался код 200, но получен {response.status_code}"
        assert response.json() == SUCCESS_RESPONSE, f"Ожидался ответ {SUCCESS_RESPONSE}, но получен {response.json()}"



