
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

    token_response = requests.post(
        f"{base_url}tokens",
        params=login_params
    )

    print("\nToken Status:", token_response.status_code)

    assert token_response.status_code == 200, token_response.text

    return token_response.json()["token"]


# ==========================================
# HELPER: GET HEADERS
# ==========================================

def get_headers():

    token = get_token()

    return {
        "Authorization": f"Bearer token={token}"
    }


# ==========================================
# HELPER: CREATE FAVORITE
# ==========================================

def create_favorite(headers):

    # Mengambil daftar favorite yang sudah tersedia
    get_response = requests.get(
        f"{base_url}favorites",
        headers=headers
    )

    assert get_response.status_code == 200, get_response.text

    existing_favorites = get_response.json()["data"]

    # Mengambil airport ID yang sudah menjadi favorite
    existing_airports = [
        favorite["attributes"]["airport"]["iata"]
        for favorite in existing_favorites
    ]

    # Daftar airport alternatif
    available_airports = [
        "KIX",
        "NRT",
        "HLP",
        "CGK",
        "DPS",
        "SUB",
        "SIN"
    ]

    # Memilih airport yang belum menjadi favorite
    airport_id = next(
        (
            airport for airport in available_airports
            if airport not in existing_airports
        ),
        None
    )

    assert airport_id is not None, \
        "Tidak ada airport tersedia untuk membuat favorite baru"

    favorite_data = {
        "airport_id": airport_id,
        "note": "Testing delete favorite API"
    }

    create_response = requests.post(
        f"{base_url}favorites",
        headers=headers,
        data=favorite_data
    )

    print("\nAirport ID:", airport_id)
    print("Create Status:", create_response.status_code)
    print("Create Response:", create_response.text)

    assert create_response.status_code == 201, create_response.text

    favorite_id = create_response.json()["data"]["id"]

    return favorite_id


# ==========================================
# POSITIVE TEST CASE
# ==========================================

# TC-001: Delete favorite menggunakan ID valid

def test_delete_favorite_using_valid_id():

    headers = get_headers()

    # Membuat favorite baru
    favorite_id = create_favorite(headers)

    print("\nFavorite ID:", favorite_id)

    # Menghapus favorite
    delete_response = requests.delete(
        f"{base_url}favorites/{favorite_id}",
        headers=headers
    )

    print("\nDelete Status:", delete_response.status_code)
    print("Delete Response:", delete_response.text)

    assert delete_response.status_code == 204


# ==========================================
# NEGATIVE TEST CASE
# ==========================================

# TC-002: Delete favorite menggunakan ID tidak ditemukan

def test_delete_favorite_using_invalid_id():

    headers = get_headers()

    response = requests.delete(
        f"{base_url}favorites/999999",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 404


# TC-003: Delete favorite tanpa token

def test_delete_favorite_without_token():

    response = requests.delete(
        f"{base_url}favorites/1"
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401


# TC-004: Delete favorite menggunakan token invalid

def test_delete_favorite_using_invalid_token():

    headers = {
        "Authorization": "Bearer token=invalid123"
    }

    response = requests.delete(
        f"{base_url}favorites/1",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401


# TC-005: Delete favorite menggunakan ID berupa huruf

def test_delete_favorite_using_alphabet_id():

    headers = get_headers()

    response = requests.delete(
        f"{base_url}favorites/abc",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 404


# TC-006: Delete favorite yang sudah dihapus sebelumnya

def test_delete_favorite_twice():

    headers = get_headers()

    # Membuat favorite baru
    favorite_id = create_favorite(headers)

    print("\nFavorite ID:", favorite_id)

    # Delete pertama
    first_response = requests.delete(
        f"{base_url}favorites/{favorite_id}",
        headers=headers
    )

    print("\nFirst Delete:", first_response.status_code)

    assert first_response.status_code == 204

    # Delete kedua menggunakan ID yang sama
    second_response = requests.delete(
        f"{base_url}favorites/{favorite_id}",
        headers=headers
    )

    print("\nSecond Delete:", second_response.status_code)
    print("Response:", second_response.text)

    assert second_response.status_code == 404
