import allure
import pytest
from helper import GenerateRandom 
from api_methods.login_courier_methods import LoginCourierMethods

NOT_FOUND_LOGIN_MSG = "Учетная запись не найдена"
MISSING_DATA_MSG = "Недостаточно данных для входа"

class TestCourierLogin:
    
    @allure.title("Курьер может авторизоваться")
    @allure.description("Тест проверяет возможность авторизации курьера")
    def test_courier_can_login(self, courier_for_login):
        
        login_data = {
            "login": courier_for_login["login"], 
            "password": courier_for_login["password"]
            }
        response = LoginCourierMethods.authorization_courier(login_data)
        
        assert response.status_code == 200, f"Ожидался код 200, но получен {response.status_code}"
        assert "id" in response.json(), f"Ожидался ответ с id, но получен {response.json()}"


    @allure.title("Негативный тест: возврат ошибки при неправильном вводе логина или пароля")
    @allure.description("Параметризованный тест проверяет код и текст ошибки при неправильном вводе логина или пароля")
    @pytest.mark.parametrize("invalid_field", ["login", "password"])
    def test_login_courier_with_invalid_field(self, invalid_field, courier_for_login):
        
        login_data = {
            "login": courier_for_login["login"], 
            "password": courier_for_login["password"]
            }
        # попытка авторизоваться с измененным логином/паролем
        login_data[invalid_field] = 'change'
        response = LoginCourierMethods.authorization_courier(login_data)
        
        assert response.status_code == 404, f"Ожидался код 404, но получен {response.status_code}"
        assert response.json()["message"] == NOT_FOUND_LOGIN_MSG, f"Ожидался ответ {NOT_FOUND_LOGIN_MSG}, но получен {response.json()}"

    @allure.step("Негативный тест: возврат ошибки при отсутствии одного из полей при авторизации курьера")
    @allure.description("Параметризованный тест проверяет код и текст ошибки при отстутствии логина или пароля")
    @pytest.mark.parametrize("remote_field", ["login", "password"])
    def test_login_courier_missing_field(self, remote_field, courier_for_login):
        
        login_data = {
            "login": courier_for_login["login"], 
            "password": courier_for_login["password"]
            }
        login_data.pop(remote_field) # Удаляем обязательное поле 
        response = LoginCourierMethods.authorization_courier(login_data)

        assert response.status_code == 400, f"Ожидался код 400, но получен {response.status_code}"
        assert response.json()["message"] == MISSING_DATA_MSG, f"Ожидался ответ {MISSING_DATA_MSG}, но получен {response.json()}"

    @allure.title("Негативный тест: авторизация под несуществующим пользователем")
    @allure.description("Тест проверяет код и текст ошибки при попытке авторизации под несуществующим пользователем")
    def test_login_nonexistent_courier(self):
        # Данные несуществующего курьера
        login_data = {
            "login": "nonexistent_user",
            "password": "some_password"
        }
    
        response = LoginCourierMethods.authorization_courier(login_data)
    
        assert response.status_code == 404, f"Ожидался код 404, но получен {response.status_code}"
        assert response.json()["message"] == NOT_FOUND_LOGIN_MSG, f"Ожидался ответ {NOT_FOUND_LOGIN_MSG}, но получен {response.json()}"

        