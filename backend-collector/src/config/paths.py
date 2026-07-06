from pathlib import Path

# -------------------------------------------------
# Projektverzeichnis
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

# -------------------------------------------------
# Verzeichnisse
# -------------------------------------------------

DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"

# -------------------------------------------------
# Dateien
# -------------------------------------------------

DB_PATH = DATA_DIR / "weather.db"

LOG_PATH = LOGS_DIR / "app.log"
ERROR_LOG_PATH = LOGS_DIR / "error.log"

# -------------------------------------------------
# Verzeichnisse automatisch anlegen
# -------------------------------------------------

DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)