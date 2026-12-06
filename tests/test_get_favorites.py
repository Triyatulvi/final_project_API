import requests
from config.config import *

# Token untuk autentikasi
headers = {
    "Authorization": "Bearer token=gA7XPaALKPerhN2B8H1KxaPu"
}

# POSITIVE TEST
def test_get_favorites():

    response = requests.get(
        f"{base_url}favorites",
        headers=headers
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200


# NEGATIVE TEST - Tanpa Token
def test_get_favorites_without_token():
    response = requests.get(
        f"{base_url}/favorites"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 401


# NEGATIVE TEST - Token Tidak Valid
def test_get_favorites_invalid_token():
    headers = {
        "Authorization": "Bearer invalid_token_123"
    }

    response = requests.get(
        f"{base_url}/favorites",
        headers=headers
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 401


# NEGATIVE TEST - Token Kosong
def test_get_favorites_empty_token():
    headers = {
        "Authorization": "Bearer "
    }

    response = requests.get(
        f"{base_url}/favorites",
        headers=headers
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 401