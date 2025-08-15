import allure

@allure.epic("Заказы")
@allure.feature("Получение списка заказов")
class TestGetOrdersList:

    @allure.title("Успешное получение списка заказов")
    def test_get_orders_list_success(self, api):
        response = api.get_orders_list()
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
