import requests
from config.config import *
from data.data import LOGIN_DATA


# ==========================================
# POSITIVE TEST CASE
# ==========================================

def test_post_token_using_valid_data():
    """
    Memastikan user berhasil mendapatkan token
    ketika email dan password valid.
    """

    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200

    json_response = response.json()

    assert "token" in json_response
    assert json_response["token"] is not None
    assert json_response["token"] != ""


# ==========================================
# NEGATIVE TEST CASE
# ==========================================

def test_post_token_using_invalid_email():
    """
    Memastikan API menolak login
    ketika email tidak terdaftar.
    """

    params = {
        "email": "triyatuldewi@gmail.com",
        "password": LOGIN_DATA["valid_user"]["password"]
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401


def test_post_token_using_invalid_password():
    """
    Memastikan API menolak login
    ketika password salah.
    """

    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": "passwordsalah123"
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401


def test_post_token_using_empty_email():
    """
    Memastikan API menolak login
    ketika email kosong.
    """

    params = {
        "email": "",
        "password": LOGIN_DATA["valid_user"]["password"]
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in [400, 401, 422]


def test_post_token_using_empty_password():
    """
    Memastikan API menolak login
    ketika password kosong.
    """

    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": ""
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in [400, 401, 422]


def test_post_token_using_empty_email_and_password():
    """
    Memastikan API menolak login
    ketika email dan password kosong.
    """

    params = {
        "email": "",
        "password": ""
    }

    response = requests.post(
        f"{base_url}tokens",
        json=params
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in [400, 401, 422]
