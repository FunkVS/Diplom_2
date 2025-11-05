import allure
import requests
from data import Urls, Endpoints, ResponseText

@allure.suite("Получение заказов конкретного пользователя")
class TestGetUserOrder:

    @allure.title("Получение заказов пользователя с авторизацией")
    def test_get_user_order_with_authorization(self, create_user):
        
        _, token = create_user
        
        with allure.step("Получение заказов пользователя с авторизацией"):
            response_get = requests.get(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}", headers={"Authorization": token})
        
        assert response_get.status_code == 200 and response_get.json()["success"] == True

    @allure.title("Получение заказов пользователя без авторизации")
    def test_get_user_order_without_authorization(self):
        
        
        with allure.step("Получение заказов пользователя без авторизации"):
            response_get = requests.get(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}")
        
        assert response_get.status_code == 401 and response_get.json()["message"] == ResponseText.GET_USER_ORDER_WITHOUT_AUTHORIZATION_401