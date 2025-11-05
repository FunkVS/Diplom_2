import random
import string


class TestData:

    def generate_random_string(self, length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    def create_user_unique_data(self):
        
        name = self.generate_random_string(10)
        email = f"{self.generate_random_string(10)}@test.com"
        password = self.generate_random_string(10)

        data = {
            "email": email,
            "password": password,
            "name": name
        }
    
        return data
    

class Urls:
    MAIN_URL = "https://stellarburgers.education-services.ru"


class Endpoints:
    CREATE_USER = "/api/auth/register"
    LOGIN_USER = "/api/auth/login"
    INTERACTION_WITH_USER_DATA = "/api/auth/user"
    INTERACTION_WITH_ORDER = "/api/orders"
    GET_USER_ORDERS = "/api/auth/register"


class ResponseText:
    DELETE_202 = "User successfully removed"
    CREATE_EXISTING_USER_403 = "User already exists"
    CREATE_USER_WITHOUT_FIELD_403 = "Email, password and name are required fields"
    LOGIN_WITH_INCORRECT_DATA_401 = "email or password are incorrect"
    CHANGE_USER_DATA_WITHOUT_AUTHORIZATION_401 = "You should be authorised"
    CREATE_ORDER_WITHOUT_INGREDIENTS_400 = "Ingredient ids must be provided"
    CREATE_ORDER_WITH_INCORRECT_INGREDIENTS_500 = "Internal Server Error"
    GET_USER_ORDER_WITHOUT_AUTHORIZATION_401 = "You should be authorised"


class Ingredients:
    KRATOR_BUN = "61c0c5a71d1f82001bdaaa6c"
    SAUSE_SPICY_X = "61c0c5a71d1f82001bdaaa72"
