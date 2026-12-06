# Mengimpor library requests untuk mengirim HTTP request ke API
import requests

# Mengimpor konfigurasi, seperti base_url dari file config
from config.config import *


# ==================================================
# POSITIVE TEST CASE
# ==================================================

def test_get_airport_id():

    # Mengirim request GET untuk mengambil data bandara dengan ID KIX
    response = requests.get(f"{base_url}airports/KIX")

    # Mengubah response JSON dari API menjadi dictionary Python
    json_response = response.json()

    # Memastikan API berhasil memberikan status code 200 (OK)
    assert response.status_code == 200

    # Memastikan ID bandara yang dikembalikan adalah KIX
    assert json_response["data"]["id"] == "KIX"

    # Memastikan tipe resource yang dikembalikan adalah airport
    assert json_response["data"]["type"] == "airport"

    # Mengambil bagian attributes agar lebih mudah mengakses detail bandara
    attributes = json_response["data"]["attributes"]

    # Memastikan nama bandara sesuai
    assert attributes["name"] == "Kansai International Airport"

    # Memastikan negara bandara adalah Japan
    assert attributes["country"] == "Japan"

    # Memastikan kota bandara adalah Osaka
    assert attributes["city"] == "Osaka"

    # Memastikan kode IATA bandara adalah KIX
    assert attributes["iata"] == "KIX"

    # Memastikan kode ICAO bandara adalah RJBB
    assert attributes["icao"] == "RJBB"

    # Memastikan latitude bandara sesuai
    assert attributes["latitude"] == "34.427299"

    # Memastikan longitude bandara sesuai
    assert attributes["longitude"] == "135.244003"

    # Memastikan ketinggian bandara adalah 26 meter
    assert attributes["altitude"] == 26

    # Memastikan timezone bandara adalah Asia/Tokyo
    assert attributes["timezone"] == "Asia/Tokyo"


# ==================================================
# NEGATIVE TEST CASE
# ==================================================

def test_get_airport_invalid_id():

    # Mengirim request GET menggunakan ID bandara yang tidak valid
    response = requests.get(f"{base_url}airports/XXX")

    # Memastikan API memberikan status 404 (Not Found)
    # karena ID bandara tidak ditemukan
    assert response.status_code == 404


def test_get_airport_special_character():

    # Mengirim request GET menggunakan karakter khusus sebagai ID
    response = requests.get(f"{base_url}airports/@#$")

    # Memastikan API memberikan status 400 atau 404
    # 400 = Bad Request, 404 = Not Found
    assert response.status_code in [400, 404]


def test_get_airport_lowercase_id():

    # Mengirim request GET menggunakan ID huruf kecil
    response = requests.get(f"{base_url}airports/kix")

    # Memeriksa apakah API menerima ID huruf kecil atau tidak
    # 200 = ID diterima, 404 = ID tidak ditemukan
    assert response.status_code in [200, 404]
