import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
import os

from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

        if not self.api_key or not self.api_secret:
            raise ValueError("API key and secret are missing. Add them in .env file.")

    def _generate_signature(self, params):
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def signed_post(self, endpoint, params):
        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = 5000
        params["signature"] = self._generate_signature(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        url = self.base_url + endpoint

        logger.info(f"POST Request URL: {url}")
        logger.info(f"Request Params: {params}")

        try:
            response = requests.post(url, headers=headers, params=params, timeout=10)
            logger.info(f"Response Status: {response.status_code}")
            logger.info(f"Response Body: {response.text}")

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error:
            logger.error(f"Network/API error: {error}")
            raise