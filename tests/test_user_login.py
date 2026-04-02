from user_client import UserClient
import pytest
import allure


class TestCourierLogin:

    @allure.title('Проверка успешного логина созданного пользователя')
    @allure.description('Создание и логин пользователя с проверкой кода и тела ответа')
    def test_login_success(self, register_new_user_and_return_response_data):
        user = UserClient()
        user_data = register_new_user_and_return_response_data
        response = user.login(user_data["email"], user_data["password"])
        assert response.status_code == 200
        assert response.json()["success"] == True

    @allure.title('Проверка ошибки при логине пользователя с неверным паролем')
    @allure.description('Попытка логина пользователя с существующим логином и неверным паролем с проверкой кода и текста ошибки')
    def test_login_with_wrong_password_error(self, register_new_user_and_return_response_data):
        user_data = register_new_user_and_return_response_data
        user = UserClient()
        response = user.login(user_data["email"], "fakepassword")
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == "email or password are incorrect"
        
    @allure.title('Проверка ошибки при логине пользователя с несуществующим логином')
    @allure.description('Попытка логина пользователя с несуществующим логином с проверкой кода и текста ошибки')
    def test_false_login_authorisation_error(self):
        user = UserClient()
        response = user.login('s0me_random_fake_login', 'password123' )
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == "email or password are incorrect"