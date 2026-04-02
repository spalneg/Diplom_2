import requests
from urls import *
import allure


class OrderClient:

    def create_order(self, ingredients, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(ORDER_URL, json={"ingredients": ingredients}, headers=headers)