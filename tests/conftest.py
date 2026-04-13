import pytest
from urls import *
from user_client import UserClient
from order_client import OrderClient
from helpers import *


@pytest.fixture
def register_new_user_and_return_response_data():
    user = UserClient()

    email = f'{generate_random_string(10)}@test.com'
    password = 'pass1234'
    name = 'Burgerman'

    response = user.create(email, password, name)
    user_data = {}
    if response.status_code == 200:
        user_data = {
        "email": email,
        "password": password,
        "name": name,
        "response": response
    }

    yield user_data

    token = response.json()["accessToken"]
    user.delete(token)

@pytest.fixture
def order():
    return OrderClient()  

@pytest.fixture
def delete_user_after_test():
    token_holder = {}
    yield token_holder
    token = token_holder.get("token")
    if token:
        UserClient().delete(token) 