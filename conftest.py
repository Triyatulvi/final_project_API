from fixtures.auth_fixture import auth_token
from services.api_client import APIClient
from config.config import base_url
import pytest


@pytest.fixture
def api_client():
    return APIClient(base_url)


@pytest.fixture
def auth_client(auth_token):
    return APIClient(base_url, token=auth_token)