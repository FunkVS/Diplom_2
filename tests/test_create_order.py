import allure
import requests
from data import Urls, Endpoints, ResponseText, Ingredients

@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, create_user):
        
        _, token = create_user

        order_data = {"ingredients": [Ingredients.KRATOR_BUN, Ingredients.SAUSE_SPICY_X]}
        
        with allure.step("Создание заказа с авторизацией"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}", data=order_data, headers={"Authorization": token})
        
        assert response_post.status_code == 200 and response_post.json()["success"] == True

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):

        order_data = {"ingredients": [Ingredients.KRATOR_BUN, Ingredients.SAUSE_SPICY_X]}
        
        with allure.step("Создание заказа с авторизацией"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}", data=order_data)
        
        assert response_post.status_code == 200 and response_post.json()["success"] == True

    @allure.title("Создание заказа без ингредиентов с авторизацией")
    def test_create_order_without_ingredients_with_authorization(self, create_user):
        
        _, token = create_user

        with allure.step("Создание заказа без ингредиентов с авторизацией"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}", headers={"Authorization": token})
        
        assert response_post.status_code == 400 and response_post.json()["message"] == ResponseText.CREATE_ORDER_WITHOUT_INGREDIENTS_400

    @allure.title("Создание заказа с некорректными ингредиентами с авторизацией")
    def test_create_order_with_incorrect_ingredients_with_authorization(self, create_user):
        
        _, token = create_user

        order_data = {"ingredients": [Ingredients.KRATOR_BUN[:-1], Ingredients.SAUSE_SPICY_X[:-1]]}

        with allure.step("Создание заказа с некорректными ингредиентами с авторизацией"):
            response_post = requests.post(url=f"{Urls.MAIN_URL}{Endpoints.INTERACTION_WITH_ORDER}", data=order_data, headers={"Authorization": token})
        
        assert response_post.status_code == 500 and ResponseText.CREATE_ORDER_WITH_INCORRECT_INGREDIENTS_500 in response_post.text