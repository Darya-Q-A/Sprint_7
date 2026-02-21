import requests
import random
import string
from curl import URL
from faker import Faker
import re
from datetime import datetime, timedelta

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
        response = requests.post(URL.COURIER_ENDPOINT, json=payload)

        # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
        if response.status_code == 201:
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(first_name)

        return login_pass
    

class OrderDataGenerator:   
     #Генерация данных для создания заказа
    faker = Faker('ru_RU')
    comment = ['Улыбнись', 'Не ной', 'Это всего лишь','Выспишься после получения диплома']
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2027, 1, 1)

    @staticmethod
    def sanitize_phone(phone): 
        sanitized_phone = re.sub(r'[^0-9]', '', phone)
        return sanitized_phone
    
    @staticmethod
    def sanitize_address(address, max_length=45):
        sanitized_address = re.sub(r'[^А-Яа-я0-9, ]', '', address)
        sanitized_address = sanitized_address[:max_length]
        return sanitized_address

    @staticmethod
    def random_date():
        time_delta = OrderDataGenerator.end_date - OrderDataGenerator.start_date
        random_days = random.randint(0, time_delta.days)
        date = OrderDataGenerator.start_date + timedelta(days=random_days)
        return date.strftime("%Y-%m-%d")

    @staticmethod
    def generate_order_body(colors=None):        
        firstName = OrderDataGenerator.faker.first_name()
        lastName = OrderDataGenerator.faker.last_name()
        address = OrderDataGenerator.sanitize_address(OrderDataGenerator.faker.address().replace("\n", ", ")  )[:40]
        metroStation = random.randint(1, 30)
        phone = OrderDataGenerator.sanitize_phone(OrderDataGenerator.faker.phone_number())
        rentTime = random.randint(1, 30)
        deliveryDate = OrderDataGenerator.random_date()
        comment = random.choice(OrderDataGenerator.comment)       

        body = {
        "firstName": firstName,
        "lastName": lastName,
        "address": address,
        "metroStation": metroStation,
        "phone": phone,
        "rentTime": rentTime,
        "deliveryDate": deliveryDate,
        "comment": comment
        }
        if colors is not None:
            body["color"] = colors

        return body