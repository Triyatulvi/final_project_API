
import requests
from config.config import *
from data.data import LOGIN_DATA


# ==========================================
# HELPER: LOGIN & GET TOKEN
# ==========================================

def get_token():

    login_params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }

    response = requests.post(
        f"{base_url}tokens",
        params=login_params
    )

    assert response.status_code == 200, response.text

    return response.json()["token"]


def get_headers():

    token = get_token()

    return {
        "Authorization": f"Bearer token={token}"
    }


# ==========================================
# HELPER: CREATE FAVORITE
# ==========================================

def create_favorite(headers):

    available_airports = [
        "KIX",
        "NRT",
        "HLP",
        "CGK",
        "DPS",
        "SUB",
        "SIN"
    ]

    for airport_id in available_airports:

        favorite_data = {
            "airport_id": airport_id,
            "note": "Testing get favorite by ID"
        }

        response = requests.post(
            f"{base_url}favorites",
            headers=headers,
            data=favorite_data
        )

        print("\nAirport:", airport_id)
        print("Create Status:", response.status_code)
        print("Create Response:", response.text)

        if response.status_code == 201:
            return response.json()["data"]["id"]

        if response.status_code == 422:
            if "already in your favorites" in response.text.lower():
                continue

        assert response.status_code == 201, response.text

    assert False, "Tidak ada airport tersedia untuk membuat favorite baru"


# ==========================================
# POSITIVE TEST CASE
# ==========================================

# TC-001: Get favorite menggunakan ID valid

def test_get_favorite_id():

    headers = get_headers()

    # Membuat favorite terlebih dahulu
    favorite_id = create_favorite(headers)

    print("\nFavorite ID:", favorite_id)

    # Mengambil detail favorite berdasarkan ID
    response = requests.get(
        f"{base_url}favorites/{favorite_id}",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200

    json_response = response.json()

    assert json_response["data"]["id"] == favorite_id
    assert json_response["data"]["type"] == "favorite"

    # Cleanup: menghapus favorite yang dibuat oleh test
    delete_response = requests.delete(
        f"{base_url}favorites/{favorite_id}",
        headers=headers
    )

    assert delete_response.status_code == 204
