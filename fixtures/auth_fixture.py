import pytest
import requests

from config.config import base_url
from data.data import LOGIN_DATA


@pytest.fixture(scope="session")
def auth_token():

    login = LOGIN_DATA["valid_user"]

    params = {
        "email": login["email"],
        "password": login["password"]
    }

    response = requests.post(
        f"{base_url}tokens",
        params=params
    )

    assert response.status_code == 200

    return response.json()["token"]