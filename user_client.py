import requests
from urls import *
import allure

class UserClient:

    @allure.step('Создание пользователя')
    def create(self, email=None, password=None, name=None):
        payload = {}
        if email:
            payload["email"] = email
        if password:
            payload["password"] = password
        if name:
            payload["name"] = name
        return requests.post(USER_REG_URL, json=payload)
    
    @allure.step('Логин пользователя')
    def login(self, email=None, password=None):
        payload = {}
        if email:
            payload["email"] = email
        if password:
            payload["password"] = password
        return requests.post(USER_LOGIN_URL, json=payload)
    
    @allure.step('Удаление пользователя')
    def delete(self, token):
        return requests.delete(USER_INFO, headers={"Authorization": token})
        
    

    
