import logging

from config import LOGGER_NAME

logger = logging.getLogger(LOGGER_NAME)


class WeatherService:

    def __init__(self, client, parser, db):
        self.client = client
        self.parser = parser
        self.db = db

    def process_city(self, city):

        logger.info(f"Processing {city}")

        raw = self.client.fetch(city)

        if raw is None:
            logger.warning(f"No data for {city}")
            return None

        logger.info(f"Raw data OK for {city}")

        parsed = self.parser.parse(raw)

        if parsed is None:
            logger.warning(f"Parse failed for {city}")
            return None

        logger.info(f"Parsed OK for {city}")

        try:
            self.db.save_weather(parsed)
        except Exception as e:
            logger.error(f"DB error for {city}: {e}")

        return parsed