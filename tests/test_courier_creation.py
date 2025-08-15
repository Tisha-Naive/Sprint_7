import pytest
from helpers.api_client import ApiClient
from helpers.data_generator import new_courier, courier_login_only

@pytest.fixture
def api():
    return ApiClient()

@pytest.fixture
def created_courier(api):
    """Создаёт курьера перед тестом и удаляет после"""
    courier = new_courier()
    api.create_courier(courier)
    login_response = api.login_courier(courier_login_only(courier["login"], courier["password"]))
    courier_id = login_response.json().get("id")
    yield courier, courier_id
    if courier_id:
        api.delete_courier(courier_id)
