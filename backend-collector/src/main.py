from config import API_KEY, CITIES

from logger import setup_logger
from database import Database
from weather_client import WeatherClient
from weather_parser import WeatherParser
from weather_service import WeatherService
from weather_collector import WeatherCollector


setup_logger()


def main():

    db = Database()
    db.init_db()

    client = WeatherClient(API_KEY)
    parser = WeatherParser()

    service = WeatherService(client, parser, db)
    collector = WeatherCollector(service)

    collector.run(CITIES)

    db.close()


if __name__ == "__main__":
    main()