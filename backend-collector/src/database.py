import sqlite3
import logging
from datetime import datetime

from config import DB_PATH

logger = logging.getLogger("weather_app")


class Database:

    def __init__(self):
        self.db_path = DB_PATH
        self.conn = None
        self.cursor = None

    def connect(self):
        """
        Baut die Verbindung zur Datenbank auf.
        Wird nur einmal geöffnet.
        """
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_path, timeout=10)
            self.cursor = self.conn.cursor()

            # SQLite robuster gegen Locks machen
            self.cursor.execute("PRAGMA journal_mode=WAL;")

    def close(self):
        """
        Schließt die Datenbankverbindung.
        """
        if self.conn:
            self.conn.close()
            self.conn = None
            self.cursor = None

    def init_db(self):
        """
        Erstellt die Tabelle, falls sie noch nicht existiert.
        """
        self.connect()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT,
                country TEXT,
                temperature REAL,
                description TEXT,
                sunrise TEXT,
                created_date TEXT,
                UNIQUE(city, created_date)
            )
        """)

        self.conn.commit()

    def save_weather(self, weather_info):
        """
        Speichert einen Datensatz.
        Existiert bereits ein Eintrag für dieselbe Stadt am selben Tag,
        wird dieser ignoriert.
        """
        self.connect()

        today = datetime.now().strftime("%Y-%m-%d")

        self.cursor.execute("""
            INSERT OR IGNORE INTO weather_data (
                city,
                country,
                temperature,
                description,
                sunrise,
                created_date
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            weather_info["city"],
            weather_info["country"],
            weather_info["temp"],
            weather_info["description"],
            weather_info["sunrise"],
            today
        ))

        self.conn.commit()

    def get_all_weather(self):
        """
        Gibt alle Datensätze zurück.
        """
        self.connect()

        self.cursor.execute("""
            SELECT
                city,
                country,
                temperature,
                description,
                sunrise,
                created_date
            FROM weather_data
            ORDER BY created_date DESC, city
        """)

        return self.cursor.fetchall()