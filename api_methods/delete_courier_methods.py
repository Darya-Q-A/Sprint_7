import requests
from curl import URL
import allure

class DeleteCourierMethods:

    #Удаляет курьера по ID
    @staticmethod
    @allure.step("Удаление курьера")
    def delete_courier(courier_id):
        
        url = URL.COURIER_ENDPOINT
        params = {"id": courier_id}
        response = requests.delete(url, params=params)
        return response
    
    