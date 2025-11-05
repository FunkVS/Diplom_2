import allure
import pytest
import requests
from data import TestData, Urls, Endpoints, ResponseText

@allure.suite("Изменение данных пользователя")
class TestChangeUserData:

    @allure.title("Изменение email пользователя c авторизацией")
    def test_change_user_email_with_authorization(self, create_user):
        
        payload, token = create_user

        modify_payload = payload.copy()
        random_data = TestData().create_user_unique_data()

        modify_payload["email"] = random_data["email"]
        
        with allure.step("Изменение email пользователя с авторизацией"):
            response_patch = requests.patch(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}", data=modify_payload, headers={"Authorization": token})
        
        assert response_patch.status_code == 200 and response_patch.json()["user"]["email"] == random_data["email"]

    @allure.title("Изменение name пользователя c авторизацией")
    def test_change_user_name_with_authorization(self, create_user):
        
        payload, token = create_user

        modify_payload = payload.copy()
        random_data = TestData().create_user_unique_data()

        modify_payload["name"] = random_data["name"]
        
        with allure.step("Изменение name пользователя c авторизацией"):
            response_patch = requests.patch(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}", data=modify_payload, headers={"Authorization": token})
        
        assert response_patch.status_code == 200 and response_patch.json()["user"]["name"] == random_data["name"]

    @allure.title("Изменение password пользователя c авторизацией")
    def test_change_user_password_with_authorization(self, create_user):
        
        payload, token = create_user

        modify_payload = payload.copy()
        random_data = TestData().create_user_unique_data()

        modify_payload["password"] = random_data["password"]
        
        with allure.step("Изменение password пользователя c авторизацией"):
            response_patch = requests.patch(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}", data=modify_payload, headers={"Authorization": token})
        
        assert response_patch.status_code == 200 and response_patch.json()["success"] == True

    @allure.title("Изменение данных пользователя без авторизации")
    @pytest.mark.parametrize("modify_field", [
        "email",
        "password",
        "name"
        ], ids=[
            "change_email_without_authorization",
            "change_password_without_authorization",
            "change_name_without_authorization"
        ])
    def test_change_user_data_without_authorization(self, create_user, modify_field):
        
        payload, _ = create_user

        modify_payload = payload.copy()
        random_data = TestData().create_user_unique_data()

        modify_payload[modify_field] = random_data[modify_field]
        
        with allure.step(f"Изменение {modify_field} пользователя без авторизации"):
            response_patch = requests.patch(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}", data=modify_payload)
        
        assert response_patch.status_code == 401 and response_patch.json()["message"] == ResponseText.CHANGE_USER_DATA_WITHOUT_AUTHORIZATION_401