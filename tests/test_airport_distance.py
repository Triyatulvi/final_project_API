import requests
from config.config import *


# ==========================================
# POSITIVE TEST CASE
# ==========================================

# TC-001: Menghitung jarak dengan airport ID valid

def test_airport_distance_using_valid_data():

    payload = {
        "from": "HLP",
        "to": "NRT"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200


# ==========================================
# NEGATIVE TEST CASE
# ==========================================

# TC-002: Menggunakan airport ID yang tidak ditemukan

def test_airport_distance_using_invalid_from():

    payload = {
        "from": "XXX",
        "to": "NRT"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-003: Menggunakan airport ID tujuan yang tidak ditemukan

def test_airport_distance_using_invalid_to():

    payload = {
        "from": "HLP",
        "to": "XXX"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-004: Parameter from kosong

def test_airport_distance_using_empty_from():

    payload = {
        "from": "",
        "to": "NRT"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-005: Parameter to kosong

def test_airport_distance_using_empty_to():

    payload = {
        "from": "HLP",
        "to": ""
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-006: Parameter from dan to kosong

def test_airport_distance_using_empty_parameters():

    payload = {
        "from": "",
        "to": ""
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-007: Tidak mengirim parameter from

def test_airport_distance_without_from():

    payload = {
        "to": "NRT"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-008: Tidak mengirim parameter to

def test_airport_distance_without_to():

    payload = {
        "from": "HLP"
    }

    response = requests.post(
        f"{base_url}airports/distance",
        json=payload
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422


# TC-009: Tidak mengirim payload

def test_airport_distance_without_payload():

    response = requests.post(
        f"{base_url}airports/distance",
        json={}
    )

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 422
