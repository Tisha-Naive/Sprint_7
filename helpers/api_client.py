import requests
import allure
from config import BASE_URL

class ApiClient:
    def __init__(self):
        self.base_url = BASE_URL

    @allure.step("Создаём курьера: {payload}")
    def create_courier(self, payload):
        return requests.post(f"{self.base_url}/courier", data=payload)

    @allure.step("Логинимся курьером: {payload}")
    def login_courier(self, payload):
        return requests.post(f"{self.base_url}/courier/login", data=payload)

    @allure.step("Удаляем курьера с id={courier_id}")
    def delete_courier(self, courier_id):
        return requests.delete(f"{self.base_url}/courier/{courier_id}")

    @allure.step("Создаём заказ: {payload}")
    def create_order(self, payload):
        return requests.post(f"{self.base_url}/orders", json=payload)

    @allure.step("Получаем список заказов")
    def get_orders_list(self):
        return requests.get(f"{self.base_url}/orders")
