
import requests


class APIClient:

    def __init__(self, base_url, token=None):
        # Menyimpan base URL API
        self.base_url = base_url

        # Membuat session untuk mengelola request
        self.session = requests.Session()

        # Jika token tersedia, masukkan ke headers
        if token:
            self.session.headers.update({
                "Authorization": f"Bearer token={token}"
            })

    # Method GET
    def get(self, endpoint, **kwargs):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            **kwargs
        )

    # Method POST
    def post(self, endpoint, **kwargs):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            **kwargs
        )

    # Method PATCH
    def patch(self, endpoint, **kwargs):
        return self.session.patch(
            f"{self.base_url}{endpoint}",
            **kwargs
        )

    # Method DELETE
    def delete(self, endpoint, **kwargs):
        return self.session.delete(
            f"{self.base_url}{endpoint}",
            **kwargs
        )
