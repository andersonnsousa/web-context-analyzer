from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    LOGS_DIR = DATA_DIR / "logs"
    ANALYSES_DIR = DATA_DIR / "analyses"
    SESSIONS_DIR = DATA_DIR / "sessions"
    TEMPLATES_DIR = PROJECT_ROOT / "templates"

    for directory in [DATA_DIR, LOGS_DIR, ANALYSES_DIR, SESSIONS_DIR]:
        directory.mkdir(exist_ok=True)

    EMAIL = os.getenv("EMAIL")
    PASSWORD = os.getenv("PASSWORD")
    CHROME_HEADLESS = os.getenv("CHROME_HEADLESS", "true").lower() == "true"