import allure
import pytest
import requests
from data import TestData, Urls, Endpoints, ResponseText

@allure.suite("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_successful_creation_unique_user(self):
        
        with allure.step("Получить данные для создания уникального пользователя"):
            payload = TestData().create_user_unique_data()
        
        with allure.step("Создать уникального пользователя"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.CREATE_USER}", data=payload)
        
        token = response_post.json()["accessToken"]
        with allure.step("Удалить пользователя после завершения автотеста"):
            response_delete = requests.delete(
                url=f'{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}',
                data=payload,
                headers={"Authorization": token}
            )

        assert response_post.status_code == 200 and response_post.json()["success"] == True

    @allure.title("Создание двух одинаковых пользователей")
    def test_create_existing_user(self, create_user):
        
        payload, _ = create_user
        
        with allure.step("Создать второго пользователя с теми же данными"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.CREATE_USER}", data=payload)
        
        assert response_post.status_code == 403 and response_post.json()["message"] == ResponseText.CREATE_EXISTING_USER_403

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", [
        "email", 
        "password", 
        "name"
    ], ids=[
        "without_email", 
        "without_password", 
        "without_name"
    ])
    def test_create_user_without_field(self, missing_field):
        
        with allure.step("Получить данные для создания уникального пользователя"):
            payload = TestData().create_user_unique_data()

        payload_without_field = payload.copy()
        del payload_without_field[missing_field]
        
        with allure.step(f"Создать пользователя без поля {missing_field}"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.CREATE_USER}", data=payload_without_field)
        
        assert response_post.status_code == 403 and response_post.json()["message"] == ResponseText.CREATE_USER_WITHOUT_FIELD_403
