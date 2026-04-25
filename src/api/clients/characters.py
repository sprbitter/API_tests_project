import allure

from src.api.models.api_models import CharacterItem

suffix_url = "/api/characters"

def get_characters_id(client, character_id, valid_status=None, timeout: int = None):

    with allure.step(f"Отправим GET-запрос на URL {suffix_url}/{character_id}"):
        response = client.get(f"{suffix_url}/{character_id}")
    if not valid_status:
        assert response.status_code == 200
        validated_date = CharacterItem.model_validate(response.json())
        return validated_date
    else:
        return response

def get_characters(client, order_by: str = "id", order_by_direction: str = "asc", page: int = 1, size: int = 50, gender: str = None, species: str = None):
    params = {
        "orderBy": order_by,
        "orderByDirection": order_by_direction,
        "page": page,
        "size": size
    }

    if gender:
        params['gender'] = gender
    if species:
        params['species'] = species

    return client.get(suffix_url, params=params)