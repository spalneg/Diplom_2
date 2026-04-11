from data import *
import allure


class TestOrderCreation:

    @allure.title('Проверка успешного создания заказа с токеном авторизации и ингредиентами')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа с существующим ингредиентом и токеном, проверка кода и тела ответа')
    def test_create_order_with_auth_and_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]
         
        response = order.create_order(VALID_INGREDIENTS, token)
        
        assert response.status_code == EXPECTED_ORDER_SUCCESS["status_code"]
        assert response.json()["success"] == EXPECTED_ORDER_SUCCESS["success"]

    @allure.title('Проверка успешного создания заказа без токена авторизации вопреки документации:)')
    @allure.description('создание заказа с существующим ингредиентом и без токена, проверка кода и тела ответа')
    def test_create_order_without_auth(self, order):
          
        response = order.create_order(VALID_INGREDIENTS)
        
        assert response.status_code == EXPECTED_ORDER_SUCCESS["status_code"]
        assert response.json()["success"] == EXPECTED_ORDER_SUCCESS["success"]

    @allure.title('Проверка ошибки создания заказа без ингредиентов')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа без ингредиентов, проверка кода и тела ответа')
    def test_create_order_without_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]

        response = order.create_order([], token)
        
        assert response.status_code == EXPECTED_ORDER_NO_INGREDIENTS["status_code"]
        assert response.json()["success"] == EXPECTED_ORDER_NO_INGREDIENTS["success"]
        assert response.json()["message"] == EXPECTED_ORDER_NO_INGREDIENTS["message"]

    @allure.title('Проверка ошибки создания заказа с несуществующим ингредиентом')
    @allure.description('Создание нового пользователя и получение токена, ' \
    'создание заказа с невалидным хешем ингредиента, проверка кода и тела ответа')
    def test_create_order_with_fake_ingredients(self, register_new_user_and_return_response_data, order):
        token = register_new_user_and_return_response_data["response"].json()["accessToken"]
    
        response = order.create_order(FAKE_INGREDIENTS, token)
        
        assert response.status_code == EXPECTED_ORDER_FAKE_INGREDIENTS["status_code"]
        assert response.json()["success"] == EXPECTED_ORDER_FAKE_INGREDIENTS["success"]