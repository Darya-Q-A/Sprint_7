import requests
import random
import string
from curl import URL
from faker import Faker
import re

class GenerateRandom:
    #Генерация данных для создания курьера
    @staticmethod
    def generate_courier_body():
        
        faker = Faker('ru_RU')
        return {
            "login": f"{faker.first_name()}_{random.randint(10, 99)}",
            "password": faker.password(),
            "firstName": faker.first_name()
        }
    
    # Регистрирует нового курьера и возвращает список [login, password, firstName]
    # Если регистрация не удалась, возвращает пустой список
    @staticmethod
    def register_new_courier_and_return_login_password():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        login_pass = []
        
        # генерируем логин, пароль и имя курьера
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        # отправляем запрос на регистрацию курьера
        response = requests.post(URL.ADD_COURIER_ENDPOINT, json=payload)

        # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
        if response.status_code == 201:
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(first_name)

        return login_pass