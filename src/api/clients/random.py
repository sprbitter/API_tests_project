suffix_url = "api/random"

def get_random_characters(client):

    return client.get(f"{suffix_url}/character")