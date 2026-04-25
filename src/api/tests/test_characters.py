import os
from pathlib import Path
from urllib.parse import urlparse

import allure
import pytest

from src.api.clients.characters import get_characters_id, get_characters
from src.api.helpers.api_client import get_client
from src.api.helpers.downloads import download_file

@allure.epic("Сервис Персонажи [Characters]")
@allure.feature("Получение информации о персонаже")
class TestCharacters:

    client = get_client(timeout=30)

    @allure.story("Получение информации о персонаже по ИД")
    @allure.tag("API")
    @allure.link(url="https://helloworld.ru")
    @pytest.mark.parametrize("character_id, character_name", [(1, "Philip J. Fry"),
                                                              (16, "Bender Bending Rodríguez"),
                                                              (425, "Turanga Leela")])
    def test_get_character_by_id(self, character_id, character_name):
        """Проверка получения информации о персонаже по ИД."""

        with allure.step(f"Получение  информации о пользователе по ИД {character_id}"):
            model_data = get_characters_id(self.client, character_id).model_dump()
        with allure.step(f"Проверим что полученное имя пользователя равно {character_name}"):
            assert model_data["name"] == character_name

    @allure.story("Попытка получить информацию о несуществующем ИД")
    def test_negative_get_character_by_id(self):
        """Негативная проверка получения информации о персонаже по ИД."""

        response = get_characters_id(self.client, character_id=0, valid_status=404)
        assert response.status_code == 404
        assert response.json()["detail"] == "Character not found"

    @allure.story("Получение списка персонажей")
    def test_get_characters(self):
        """Получение списка персонажей"""

        response = get_characters(self.client)
        assert response.status_code == 200
        assert len(response.json()["items"]) == 50

    @allure.story("Получение изображения персонажа")
    @allure.issue(url="example.com", name="Ссылка на баг")
    def test_download_image(self):
        """Загрузка изображения"""

        with allure.step("Получим ссылку на картинку"):
            response = get_characters_id(self.client, character_id=1, valid_status=True, timeout=30)
            image_url = response.json()["image"]

        filename = Path(urlparse(image_url).path).name
        image_response = self.client.get(image_url, timeout=15)

        image_content = image_response.content

        download_file(filename, image_content)

        print(response.json())
        assert os.path.exists(filename), "Файл не был сохранен"