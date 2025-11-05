import allure
import pytest
import requests
from data import TestData, Urls, Endpoints, ResponseText


@pytest.fixture
def create_user():

    with allure.step("Получить данные для создания уникального пользователя"):
        payload = TestData().create_user_unique_data()
        
    with allure.step("Создать уникального пользователя"):
        response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.CREATE_USER}", data=payload)
    
    assert response_post.status_code == 200 and response_post.json()["success"] is True
    token = response_post.json()["accessToken"]

    yield payload, token

    with allure.step("Удалить пользователя после завершения автотеста"):
        response_delete = requests.delete(f'{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_USER_DATA}', data=payload, headers={"Authorization": token})
        
    assert response_delete.status_code == 202 and response_delete.json()["message"] == ResponseText.DELETE_202