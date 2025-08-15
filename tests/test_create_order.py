import pytest
import allure
from helpers.data_generator import order_payload

@allure.epic("Заказы")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    @allure.title("Создание заказа с цветами: {colors}")
    def test_create_order_with_colors(self, api, colors):
        payload = order_payload(colors)
        response = api.create_order(payload)
        assert response.status_code == 201
        assert "track" in response.json()
