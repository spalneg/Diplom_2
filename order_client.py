import requests
from urls import *
import allure


class OrderClient:

    @allure.step('Создание заказа')
    def create_order(self, ingredients, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(ORDER_URL, json={"ingredients": ingredients}, headers=headers)