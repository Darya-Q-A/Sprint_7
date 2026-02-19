import pytest
from helper import GenerateRandom, OrderDataGenerator
from api_methods.add_courier_methods import CourierMethods
from api_methods.login_courier_methods import LoginCourierMethods
from api_methods.delete_courier_methods import DeleteCourierMethods
from api_methods.add_order_methods import AddOrderMethods
from api_methods.cancel_order_methods import CancelOrderMethods
from curl import URL

SUCCESS_RESPONSE = {"ok": True}

#Создаёт курьера и возвращает его ID и удаляет
@pytest.fixture
def courier_for_login():
    courier_data = GenerateRandom.register_new_courier_and_return_login_password()
    login, password, first_name = courier_data
    auth_response = LoginCourierMethods.authorization_courier({
        "login": login, 
        "password": password
        })
    courier_id = auth_response.json()["id"]
    
    yield {"login": login, "password": password, "id": courier_id}

    delete_response = DeleteCourierMethods.delete_courier(courier_id)
    


@pytest.fixture
def courier_for_create():
    
    courier_data = GenerateRandom.generate_courier_body()
    response = CourierMethods.register_new_courier(courier_data=courier_data)
    auth_response = LoginCourierMethods.authorization_courier({
        "login": courier_data["login"],
        "password": courier_data["password"]
    })
    courier_id = auth_response.json()["id"]
    
    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "first_name": courier_data["firstName"],
        "id": courier_id
    }
    
    delete_response = DeleteCourierMethods.delete_courier(courier_id)



    