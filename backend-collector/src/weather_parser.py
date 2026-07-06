import logging
from datetime import datetime

from config import LOGGER_NAME

logger = logging.getLogger(LOGGER_NAME)

class WeatherParser:

    @staticmethod
    def parse(data):

        if not data:
            return None

        try:
            return {
                "temp": round(data["main"]["temp"], 2),
                "city": data["name"],
                "country": data["sys"]["country"],
                "description": data["weather"][0]["description"],
                "sunrise": datetime.fromtimestamp(
                    data["sys"]["sunrise"]
                ).strftime("%d.%m.%Y %H:%M")
            }

        except (KeyError, TypeError) as e:
            logging.error(f"Parse error: {e}")
            return None