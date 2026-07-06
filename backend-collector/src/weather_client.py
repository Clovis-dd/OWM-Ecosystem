import requests
import time
import logging

from config import (
    COUNTRY,
    REQUEST_TIMEOUT,
    MAX_RETRIES,
)

logger = logging.getLogger("weather_app")


class WeatherClient:

    def __init__(self, api_key):
        self.api_key = api_key
        self.retries = MAX_RETRIES

    def fetch(self, city):

        logger.info(f"Requesting data for {city}")

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city},{COUNTRY}"
            f"&appid={self.api_key}"
            f"&lang=de"
            f"&units=metric"
        )

        for attempt in range(1, self.retries + 1):

            try:
                response = requests.get(
                    url,
                    timeout=REQUEST_TIMEOUT
                )
                response.raise_for_status()
                return response.json()

            except requests.exceptions.RequestException as e:
                logger.warning(
                    f"[{city}] Attempt {attempt}/{self.retries} failed: {e}"
                )

                time.sleep(2 * attempt)  # exponential backoff

        logger.error(f"[{city}] All retry attempts failed")
        return None