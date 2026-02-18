import pytest
from helper import GenerateRandom
from api_methods.add_courier_methods import CourierMethods
import allure


SUCCESS_RESPONSE = {"ok": True}
DUPLICATE_LOGIN_MSG = "Этот логин уже используется. Попробуйте другой."
MISSING_DATA_MSG = "Недостаточно данных для создания учетной записи"

class TestCreateCourier:

    @allure.step("Тест на создание курьера")
    def test_create_courier(self):
        courier_data = GenerateRandom.generate_courier_body()
        response = CourierMethods.register_new_courier(courier_data = courier_data)

        assert response.status_code == 201, f"Ожидался код 201, но получен {response.status_code}"
        assert response.json() == SUCCESS_RESPONSE, f"Ожидался ответ {SUCCESS_RESPONSE}, но получен {response.json()}"


    @allure.step("Тест на невозможность создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self):
        # создаём курьера в первый раз
        courier_data = GenerateRandom.generate_courier_body()
        first_response = CourierMethods.register_new_courier(courier_data = courier_data)

        assert first_response.status_code == 201, f"ожидался код 201, но получен {first_response.status_code}"

        # повторная попытка создать курьера с теми же данными
        second_response = CourierMethods.register_new_courier(courier_data = courier_data)

        assert second_response.status_code == 409, f"Ожидался код 409, но получен {second_response.status_code}"
        assert second_response.json()["message"] == DUPLICATE_LOGIN_MSG, f"Ожидался ответ {DUPLICATE_LOGIN_MSG}, но получен {second_response.json()}"
   


    @allure.step("Негативный тест: возврат ошибки при отсутствии одного из полей при создании курьера")
    @pytest.mark.parametrize("remote_field", ["login", "password"])
    def test_create_courier_missing_field(self, remote_field):
        courier_data = GenerateRandom.generate_courier_body()
        courier_data.pop(remote_field)  # Удаляем обязательное поле    
        response = CourierMethods.register_new_courier(courier_data=courier_data)

        assert response.status_code == 400, f"Ожидался код 400, но получен {response.status_code}"
        assert response.json()["message"] == MISSING_DATA_MSG, f"Ожидался ответ {MISSING_DATA_MSG}, но получен {response.json()}"
    


    @allure.step("Негативный тест: возврат ошибки при попытки создать курьера с уже существующим логином")
    @pytest.mark.parametrize("reditable_field", ["password", "firstName"])
    def test_create_courier_with_existing_login(self, reditable_field):
        # создаём курьера в первый раз
        courier_data = GenerateRandom.generate_courier_body()
        first_response = CourierMethods.register_new_courier(courier_data = courier_data)
        assert first_response.status_code == 201, f"ожидался код 201, но получен {first_response.status_code}"

        # повторная попытка создать курьера с уже существующим логином (password и firstName меняем)
        courier_data[reditable_field] = 'change'  # меняем значение поля 
        second_response = CourierMethods.register_new_courier(courier_data = courier_data)

        assert second_response.status_code == 409, f"Ожидался код 409, но получен {second_response.status_code}"
        assert second_response.json()["message"] == DUPLICATE_LOGIN_MSG, f"Ожидался ответ {DUPLICATE_LOGIN_MSG}, но получен {second_response.json()}"

