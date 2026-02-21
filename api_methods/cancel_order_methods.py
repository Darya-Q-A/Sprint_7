import requests
from curl import URL
import allure

class CancelOrderMethods:

    #Отменяет заказ
    @staticmethod
    @allure.step("Отмена заказа")
    def cancel_order(order_track):
        
        url = URL.CANCEL_ENDPOINT
        params = {"track": order_track}
        return requests.put(url,params=params)
    
         