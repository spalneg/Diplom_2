from user_client import UserClient
from order_client import OrderClient
import pytest
import allure


class TestOrderCreation:

    @allure.title('Проверка успешного создания заказа с токеном авторизации и ингредиентами')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа с существующим ингредиентом и токеном, проверка кода и тела ответа')
    def test_create_order_with_auth_and_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]
        ingredients = ["61c0c5a71d1f82001bdaaa6c"]  
        
        response = order.create_order(ingredients, token)
        
        assert response.status_code == 200
        assert response.json()["success"] == True

    @allure.title('Проверка успешного создания заказа без токена авторизации вопреки документации:)')
    @allure.description('создание заказа с существующим ингредиентом и без токена, проверка кода и тела ответа')
    def test_create_order_without_auth(self, order):
        ingredients = ["61c0c5a71d1f82001bdaaa6c"]  
        
        response = order.create_order(ingredients)
        
        assert response.status_code == 200
        assert response.json()["success"] == True

    @allure.title('Проверка ошибки создания заказа без ингредиентов')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа без ингредиентов, проверка кода и тела ответа')
    def test_create_order_without_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]
        ingredients = []

        response = order.create_order(ingredients, token)
        
        assert response.status_code == 400
        assert response.json()["success"] == False
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title('Проверка ошибки создания заказа с несуществующим ингредиентом')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа с невалидным хешем ингредиента, проверка кода и тела ответа')
    def test_create_order_with_fake_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]
        ingredients = ["42c0c5a71d1f88881bdaaa7c"]

        response = order.create_order(ingredients, token)
        
        assert response.status_code == 400
        assert response.json()["success"] == False