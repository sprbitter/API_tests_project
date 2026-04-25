import allure

from src.api.clients.random import get_random_characters
from src.api.helpers.api_client import get_client


class TestRandom:

    client = get_client(timeout=30)

    @allure.story("Получение случайного персонажа по его ИД")
    def test_get_random_character(self):
        """Получение случайного персонажа"""

        response = get_random_characters(self.client)
        assert response.status_code == 200
