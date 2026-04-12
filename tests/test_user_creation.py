from user_client import UserClient
import pytest
import allure
from helpers import *
from urls import *
from data import *

class TestUserCreation:
    
    @allure.title('Проверка кода и текста ответа при успешном создании пользователя ')
    @allure.description('Создание нового пользователя и проверка кода и текста ответа')    
    def test_user_is_created(self, delete_user_after_test):
        user = UserClient()
        email = f'{generate_random_string(10)}@test.com'
        
        response = user.create(email, USER_PASSWORD, USER_NAME)
        delete_user_after_test["token"] = response.json()["accessToken"]

        assert response.status_code == EXPECTED_USER_CREATED["status_code"]
        assert response.json()["success"] == EXPECTED_USER_CREATED["success"]

    @allure.title('Проверка ошибки создания двух одинаковых пользователей')
    @allure.description('Успешное создание пользователя, проверка кода и текста ошибки при попытке создать пользователя с одинаковыми данными почты, пароля, имени')
    def test_same_user_creation_error(self, register_new_user_and_return_response_data):
        user = register_new_user_and_return_response_data
        user_clone = UserClient()
        
        response = user_clone.create(user["email"], user["password"], user["name"])
        
        assert response.status_code == EXPECTED_USER_ALREADY_EXISTS["status_code"]
        assert response.json()["success"] == EXPECTED_USER_ALREADY_EXISTS["success"]
        assert response.json()["message"] == EXPECTED_USER_ALREADY_EXISTS["message"]

    @allure.title('Проверка кода и текста ошибки создания пользователя без заполнения' \
    ' одного из обязательных полей (почты, пароля, имени)')
    @allure.description('Попытка создания пользователя без почты с проверкой кода и текста ошибки, ' \
    'попытка создания пользователя без пароля с проверкой кода и текста ошибки, ' \
    'поверка создания пользователя без имени с провекой кода и текста ответа')
    @pytest.mark.parametrize("email, password, name", USERS_WITHOUT_REQUIRED_FIELD)
    def test_user_creation_without_requiered_field_error(self, email, password, name):
        user = UserClient()

        response = user.create(email, password, name)
        
        assert response.status_code == EXPECTED_REQUIRED_FIELD_MISSING["status_code"]
        assert response.json()["success"] == EXPECTED_REQUIRED_FIELD_MISSING["success"]
        assert response.json()["message"] == EXPECTED_REQUIRED_FIELD_MISSING["message"]