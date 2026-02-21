class URL:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
    LOGIN_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier/login"
    
    ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders"
    CANCEL_ENDPOINT = f"{ORDER_ENDPOINT}/cancel"

    