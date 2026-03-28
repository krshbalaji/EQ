import os
import requests
import hashlib
from dotenv import load_dotenv

load_dotenv()


class FyersAuth:

    def __init__(self):
        self.app_id = os.getenv("FYERS_APP_ID")
        self.secret_key = os.getenv("FYERS_SECRET_KEY")
        self.redirect_uri = os.getenv("FYERS_REDIRECT_URI")

    def get_auth_url(self):
        return f"https://api.fyers.in/api/v3/generate-authcode?client_id={self.app_id}&redirect_uri={self.redirect_uri}&response_type=code&state=quant"

    def generate_token(self, auth_code):
        url = "https://api.fyers.in/api/v3/token"

        app_id_hash = hashlib.sha256(
            f"{self.app_id}:{self.secret_key}".encode()
        ).hexdigest()

        payload = {
            "grant_type": "authorization_code",
            "appIdHash": app_id_hash,
            "code": auth_code
        }

        response = requests.post(url, json=payload)
        return response.json()