import requests
from config.config import *


# ==========================================
# POSITIVE TEST CASE
# ==========================================

def test_get_airport_id():

    # Mengirim request GET untuk mengambil seluruh data bandara
    response = requests.get(f"{base_url}airports")

    # Mengubah response JSON menjadi dictionary Python
    json_response = response.json()

    # Memastikan API berhasil mengembalikan status code 200
    assert response.status_code == 200

    # Memastikan response memiliki key data
    assert "data" in json_response

    # Memastikan data yang dikembalikan berbentuk list
    assert isinstance(json_response["data"], list)

    # Memastikan data bandara tidak kosong
    assert len(json_response["data"]) > 0

    # Memeriksa setiap data bandara yang dikembalikan API
    for airport in json_response["data"]:

        # Memastikan setiap bandara memiliki ID
        assert "id" in airport

        # Memastikan setiap bandara memiliki type
        assert airport["type"] == "airport"

        # Memastikan setiap bandara memiliki attributes
        assert "attributes" in airport

    # Menampilkan status code dan response API
    print(response.status_code)
    print(response.text)


# ==========================================
# NEGATIVE TEST CASE
# ==========================================

def test_get_airport_post_method():

    # Mengirim request menggunakan method POST
    # Padahal endpoint ini digunakan untuk mengambil data
    response = requests.post(f"{base_url}airports")

    # Memastikan method POST tidak diterima
    assert response.status_code in [404, 405]


def test_get_airport_put_method():

    # Mengirim request menggunakan method PUT
    response = requests.put(f"{base_url}airports")

    # Memastikan method PUT tidak diterima
    assert response.status_code in [404, 405]


def test_get_airport_invalid_endpoint():

    # Mengirim request GET ke endpoint yang tidak tersedia
    response = requests.get(f"{base_url}airports-invalid")

    # Memastikan API memberikan status 404 (Not Found)
    assert response.status_code == 404
