VALID_INGREDIENTS = ["61c0c5a71d1f82001bdaaa6c"]
FAKE_INGREDIENTS = ["42c0c5a71d1f88881bdaaa7c"]

USER_PASSWORD = 'pass1234'
USER_NAME = 'Burgerman'

USERS_WITHOUT_REQUIRED_FIELD = [
    (None, "12345qwE!", "Burgerman"),
    ("burgerhero749Q@test.com", None, "Burgerman"),
    ("burgeruser42@test.com", "qwerty1234", None)
]

EXPECTED_ORDER_SUCCESS = {
    "status_code": 200,
    "success": True
}

EXPECTED_ORDER_NO_INGREDIENTS = {
    "status_code": 400,
    "success": False,
    "message": "Ingredient ids must be provided"
}

EXPECTED_ORDER_FAKE_INGREDIENTS = {
    "status_code": 400,
    "success": False
}

EXPECTED_USER_CREATED = {
    "status_code": 200,
    "success": True
}

EXPECTED_USER_ALREADY_EXISTS = {
    "status_code": 403,
    "success": False,
    "message": "User already exists"
}

EXPECTED_REQUIRED_FIELD_MISSING = {
    "status_code": 403,
    "success": False,
    "message": "Email, password and name are required fields"
}

EXPECTED_LOGIN_SUCCESS = {
    "status_code": 200,
    "success": True
}

EXPECTED_LOGIN_ERROR = {
    "status_code": 401,
    "success": False,
    "message": "email or password are incorrect"
}