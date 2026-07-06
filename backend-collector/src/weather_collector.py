import logging
from config import LOGGER_NAME

logger = logging.getLogger(LOGGER_NAME)


class WeatherCollector:

    def __init__(self, service):
        self.service = service

    def run(self, cities):

        results = []

        for city in cities:

            result = self.service.process_city(city)

            if result:
                results.append(result)

        logger.info(f"Processed {len(results)} cities")

        return results