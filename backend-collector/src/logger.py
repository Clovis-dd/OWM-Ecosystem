import logging

from config import (
    LOG_PATH,
    ERROR_LOG_PATH,
    LOG_LEVEL,
    LOG_FORMAT,
    CONSOLE_FORMAT,
)


def setup_logger():
    """
    Erstellt und konfiguriert den zentralen Logger der Anwendung.

    Es werden drei Handler eingerichtet:

    - Console Handler
    - File Handler (app.log)
    - Error File Handler (error.log)

    Durch die Abfrage auf bestehende Handler wird verhindert,
    dass bei mehrfachen Imports doppelte Logeinträge entstehen.
    """

    logger = logging.getLogger("weather_app")
    logger.setLevel(LOG_LEVEL)

    # -------------------------------------------------
    # Doppelte Handler verhindern
    # -------------------------------------------------

    if logger.handlers:
        return logger

    # -------------------------------------------------
    # Formatter
    # -------------------------------------------------

    console_formatter = logging.Formatter(CONSOLE_FORMAT)

    file_formatter = logging.Formatter(LOG_FORMAT)

    # -------------------------------------------------
    # Console Handler
    # -------------------------------------------------

    console_handler = logging.StreamHandler()
    console_handler.setLevel(LOG_LEVEL)
    console_handler.setFormatter(console_formatter)

    # -------------------------------------------------
    # File Handler (app.log)
    # -------------------------------------------------

    file_handler = logging.FileHandler(
        LOG_PATH,
        encoding="utf-8"
    )

    file_handler.setLevel(LOG_LEVEL)
    file_handler.setFormatter(file_formatter)

    # -------------------------------------------------
    # Error File Handler (error.log)
    # -------------------------------------------------

    error_handler = logging.FileHandler(
        ERROR_LOG_PATH,
        encoding="utf-8"
    )

    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(file_formatter)

    # -------------------------------------------------
    # Handler registrieren
    # -------------------------------------------------

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)

    return logger