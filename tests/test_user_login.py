from user_client import UserClient
import allure
from data import *


class TestUserLogin:

    @allure.title('Проверка успешного логина созданного пользователя')
    @allure.description('Создание и логин пользователя с проверкой кода и тела ответа')
    def test_login_success(self, register_new_user_and_return_response_data):
        user = UserClient()
        user_data = register_new_user_and_return_response_data
        
        response = user.login(user_data["email"], user_data["password"])
        
        assert response.status_code == EXPECTED_LOGIN_SUCCESS["status_code"]
        assert response.json()["success"] == EXPECTED_LOGIN_SUCCESS["success"]

    @allure.title('Проверка ошибки при логине пользователя с неверным паролем')
    @allure.description('Попытка логина пользователя с существующим логином и неверным паролем с проверкой кода и текста ошибки')
    def test_login_with_wrong_password_error(self, register_new_user_and_return_response_data):
        user_data = register_new_user_and_return_response_data
        user = UserClient()
        
        response = user.login(user_data["email"], "fakepassword")
        
        assert response.status_code == EXPECTED_LOGIN_ERROR["status_code"]
        assert response.json()["success"] == EXPECTED_LOGIN_ERROR["success"]
        assert response.json()["message"] == EXPECTED_LOGIN_ERROR["message"]

    @allure.title('Проверка ошибки при логине пользователя с несуществующим логином')
    @allure.description('Попытка логина пользователя с несуществующим логином с проверкой кода и текста ошибки')
    def test_false_login_authorisation_error(self):
        user = UserClient()
        
        response = user.login('s0me_random_fake_login', 'password123' )
        
        assert response.status_code == EXPECTED_LOGIN_ERROR["status_code"]
        assert response.json()["success"] == EXPECTED_LOGIN_ERROR["success"]
        assert response.json()["message"] == EXPECTED_LOGIN_ERROR["message"]