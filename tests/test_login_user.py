import allure
import pytest
import requests
from data import Urls, Endpoints, ResponseText

@allure.suite("Логин пользователя")
class TestLoginUser:

    @allure.title("Авторизация под существующим пользователем")
    def test_login_existing_user(self, create_user):
        
        payload, _ = create_user
        
        with allure.step("Авторизоваться под существующим пользователем"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.LOGIN_USER}", data=payload)
        
        assert response_post.status_code == 200 and response_post.json()["success"] == True

    @allure.title("Авторизация с неверными данными")
    @pytest.mark.parametrize("modify_field", ["email", "password"])
    def test_login_with_incorrect_data(self, create_user, modify_field):
        
        payload, _ = create_user

        modify_payload = payload.copy()

        modify_payload[modify_field] = "Test123"
        
        with allure.step(f"Авторизоваться c некорректным {modify_field}"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.LOGIN_USER}", data=modify_payload)
        
        assert response_post.status_code == 401 and response_post.json()["message"] == ResponseText.LOGIN_WITH_INCORRECT_DATA_401