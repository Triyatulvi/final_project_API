import requests
from config.config import *

# Token untuk autentikasi
headers = {
    "Authorization": "Bearer token=gA7XPaALKPerhN2B8H1KxaPu"
}

# POSITIVE TEST
def test_create_favorite_airport():

    # Menentukan bandara yang ingin ditambahkan
    airport_id = "KIX"

    # Mengambil daftar favorite terlebih dahulu
    get_response = requests.get(
        f"{base_url}favorites",
        headers=headers
    )

    # Memastikan GET berhasil
    assert get_response.status_code == 200

    # Mengubah response menjadi JSON
    favorites = get_response.json()["data"]

    # Mengecek apakah bandara sudah ada di daftar favorite
    existing_airports = [
        item["attributes"]["airport"].get("iata")
        for item in favorites
    ]

    # Jika bandara sudah ada, test tidak perlu menambahkan lagi
    if airport_id in existing_airports:
        print(f"{airport_id} sudah ada di favorites")
        return

    # Menyiapkan data bandara yang akan ditambahkan
    payload = {
        "airport_id": airport_id,
        "note": "good airport"
    }

    # Mengirim request POST untuk membuat favorite
    response = requests.post(
        f"{base_url}favorites",
        headers=headers,
        json=payload
    )

    # Menampilkan hasil response
    print(response.status_code)
    print(response.text)

    # Memastikan favorite berhasil dibuat
    assert response.status_code == 201

    # Memastikan bandara yang ditambahkan sesuai
    json_response = response.json()

    assert json_response["data"]["attributes"]["airport"]["iata"] == airport_id


# TC-007: Tanpa Authorization

def test_create_favorite_without_token():

    payload = {
        "airport_id": "KIX",
        "note": "good airport"
    }

    response = requests.post(
        f"{base_url}favorites",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401


# TC-008: Token invalid

def test_create_favorite_with_invalid_token():

    headers = {
        "Authorization": "Bearer token=invalid123"
    }

    payload = {
        "airport_id": "KIX",
        "note": "good airport"
    }

    response = requests.post(
        f"{base_url}favorites",
        headers=headers,
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 401

    

