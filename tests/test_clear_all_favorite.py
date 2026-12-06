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
# HELPER: CLEAR ALL FAVORITE
# ==========================================

def clear_all_favorite(headers):

    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    assert response.status_code == 204, response.text

    return response


# ==========================================
# HELPER: CREATE FAVORITE
# ==========================================

def create_favorite(headers, airport_id):

    favorite_data = {
        "airport_id": airport_id,
        "note": "Testing clear all favorite"
    }

    response = requests.post(
        f"{base_url}favorites",
        headers=headers,
        data=favorite_data
    )

    print(f"\nCreate {airport_id}: {response.status_code}")
    print("Response:", response.text)

    if response.status_code == 201:
        return response.json()["data"]["id"]

    # Jika airport sudah menjadi favorite, coba airport lain
    if response.status_code == 422:
        if "already in your favorites" in response.text.lower():
            return None

    assert response.status_code == 201, response.text


# ==========================================
# HELPER: CREATE MULTIPLE FAVORITES
# ==========================================

def create_multiple_favorites(headers, total):

    available_airports = [
        "KIX",
        "NRT",
        "HLP",
        "CGK",
        "DPS",
        "SUB",
        "SIN"
    ]

    favorite_ids = []

    for airport_id in available_airports:

        if len(favorite_ids) == total:
            break

        favorite_id = create_favorite(headers, airport_id)

        if favorite_id is not None:
            favorite_ids.append(favorite_id)

    assert len(favorite_ids) == total, \
        f"Hanya berhasil membuat {len(favorite_ids)} dari {total} favorite"

    return favorite_ids


# ==========================================
# POSITIVE TEST CASE
# ==========================================

# TC-001: Clear all ketika terdapat banyak favorite

def test_clear_all_favorite_with_multiple_data():

    headers = get_headers()

    # Membuat 3 favorite berbeda
    favorite_ids = create_multiple_favorites(headers, 3)

    assert len(favorite_ids) == 3

    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 204


# TC-002: Clear all ketika hanya terdapat satu favorite

def test_clear_all_favorite_with_single_data():

    headers = get_headers()

    favorite_ids = create_multiple_favorites(headers, 1)

    assert len(favorite_ids) == 1

    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)

    assert response.status_code == 204


# TC-003: Clear all ketika tidak ada favorite

def test_clear_all_favorite_with_empty_data():

    headers = get_headers()

    # Memastikan kondisi awal kosong
    clear_all_favorite(headers)

    # Melakukan clear all ketika data kosong
    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 204


# TC-004: Memastikan seluruh favorite berhasil dihapus

def test_verify_all_favorite_deleted():

    headers = get_headers()

    # Membuat 3 favorite
    favorite_ids = create_multiple_favorites(headers, 3)

    # Menghapus seluruh favorite
    delete_response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    assert delete_response.status_code == 204

    # Memeriksa daftar favorite setelah dihapus
    get_response = requests.get(
        f"{base_url}favorites",
        headers=headers
    )

    print("\nGET Status:", get_response.status_code)
    print("GET Response:", get_response.text)

    assert get_response.status_code == 200

    json_response = get_response.json()

    assert len(json_response["data"]) == 0, \
        "Masih terdapat favorite setelah clear all"

# ==========================================
# NEGATIVE TEST CASE
# ==========================================

# TC-005: Clear all tanpa Authorization header

def test_clear_all_favorite_without_token():

    response = requests.delete(
        f"{base_url}favorites/clear_all"
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401


# TC-006: Clear all menggunakan token tidak valid

def test_clear_all_favorite_with_invalid_token():

    headers = {
        "Authorization": "Bearer token=invalid_token"
    }

    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401


# TC-007: Clear all menggunakan format Authorization yang salah

def test_clear_all_favorite_with_invalid_authorization_format():

    headers = {
        "Authorization": "invalid_format"
    }

    response = requests.delete(
        f"{base_url}favorites/clear_all",
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401
