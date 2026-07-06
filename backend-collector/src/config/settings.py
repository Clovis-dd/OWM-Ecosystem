import os

from dotenv import load_dotenv

from .paths import PROJECT_ROOT

# -------------------------------------------------
# .env laden
# -------------------------------------------------

load_dotenv(PROJECT_ROOT / ".env")

# -------------------------------------------------
# API
# -------------------------------------------------

API_KEY: str | None = os.getenv("OWM_API_KEY")

if not API_KEY:
    raise ValueError(
        "OWM_API_KEY wurde nicht gefunden. "
        "Bitte die .env-Datei überprüfen."
    )

# -------------------------------------------------
# API-Einstellungen
# -------------------------------------------------

COUNTRY: str = "de"

REQUEST_TIMEOUT: int = 10

MAX_RETRIES: int = 3

# -------------------------------------------------
# Städte
# -------------------------------------------------

CITIES: list[str] = [
    "Berlin",
    "Aachen",
    "Stuttgart",
    "Dresden",
]