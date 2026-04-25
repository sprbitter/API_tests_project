suffix_url = "/api/users"

def post_users(client, name: str, surname: str, middleName: str, email: str, username: str, password: str, isSubscribed: bool):
    json_body = {
        "name": name,
        "surname": surname,
        "middleName": middleName,
        "email": email,
        "username": username,
        "password": password,
        "isSubscribed": isSubscribed,
    }

    return client.post(suffix_url, json=json_body)

def get_users(client, username: str, page: int = 1, size: int = 50):
    params = {
        "query": username,
        "page": page,
        "size": size,
    }

    return client.get(suffix_url, params=params)

def put_users(client, name: str, middle_name: str, surname: str):
    json_body = {
        "name": name,
        "middleName": middle_name,
        "surname": surname
    }

    return client.put(suffix_url, json=json_body)

def get_users_me(client):
    return client.get(f"{suffix_url}/me")
