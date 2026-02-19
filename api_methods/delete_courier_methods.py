import requests
from curl import URL
import allure

class DeleteCourierMethods:

    #Удаляет курьера по ID
    @staticmethod
    @allure.step("Удаление курьера")
    def delete_courier(courier_id):
        
        url = f"{URL.COURIER_ENDPOINT}"
        payload = {"id": courier_id}
        response = requests.delete(url, json=payload)
        return response