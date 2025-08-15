import pytest
import allure
from helpers.data_generator import courier_login_only, new_courier

@allure.epic("Курьеры")
@allure.feature("Авторизация курьера")
class TestCourierLogin:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, api, created_courier):
        courier, _ = created_courier
        login_data = courier_login_only(courier["login"], courier["password"])
        response = api.login_courier(login_data)
        assert response.status_code == 200
        assert "id" in response.json()

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    @allure.title("Авторизация без обязательного поля {missing_field}")
    def test_login_missing_field(self, api, created_courier, missing_field):
        courier, _ = created_courier
        login_data = courier_login_only(courier["login"], courier["password"])
        login_data.pop(missing_field)
        response = api.login_courier(login_data)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.text

    @allure.title("Авторизация с неверными учётными данными")
    def test_login_with_wrong_credentials(self, api, created_courier):
        courier, _ = created_courier
        login_data = courier_login_only("wronglogin", courier["password"])
        response = api.login_courier(login_data)
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text

    @allure.title("Авторизация под несуществующим пользователем")
    def test_login_nonexistent_user(self, api):
        login_data = courier_login_only("notexist", "pass123")
        response = api.login_courier(login_data)
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text
