from user_client import UserClient
import pytest
import allure


class TestUserCreation:
    
    @allure.title('Проверка кода и текста ответа при успешном создании пользователя ')
    @allure.description('Создание нового пользователя и проверка кода и текста ответа')    
    def test_user_is_created(self, register_new_user_and_return_response_data):
        response = register_new_user_and_return_response_data["response"]
        assert response.status_code == 200
        assert response.json()["success"] == True

    @allure.title('Проверка ошибки создания двух одинаковых пользователей')
    @allure.description('Успешное создание пользователя, проверка кода и текста ошибки при попытке создать пользователя с одинаковыми данными почты, пароля, имени')
    def test_same_user_creation_error(self, register_new_user_and_return_response_data):
        user = register_new_user_and_return_response_data
        user_clone = UserClient()
        
        response = user_clone.create(user["email"], user["password"], user["name"])
        
        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == "User already exists"

    @allure.title('Проверка кода и текста ошибки создания пользователя без заполнения' \
    ' одного из обязательных полей (почты, пароля, имени)')
    @allure.description('Попытка создания пользователя без почты с проверкой кода и текста ошибки, ' \
    'попытка создания пользователя без пароля с проверкой кода и текста ошибки, ' \
    'поверка создания пользователя без имени с провекой кода и текста ответа')
    @pytest.mark.parametrize("email, password, name", [
    (None, "12345qwE!", "Burgerman"),
    ("burgerhero749Q@test.com", None, "Burgerman"),
    ("burgeruser42@test.com", "qwerty1234", None)])
    def test_user_creation_without_requiered_field_error(self, email, password, name):
        user = UserClient()

        response = user.create(email, password, name)
        
        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == "Email, password and name are required fields" 