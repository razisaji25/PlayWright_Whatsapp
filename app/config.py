from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

STATE_DIR = BASE_DIR / "state"
DOWNLOADS_DIR = BASE_DIR / "downloads"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

STORAGE_STATE_PATH = STATE_DIR / "storage_state.json"

WHATSAPP_URL = "https://web.whatsapp.com"

HEADLESS = False
LOGIN_TIMEOUT_MS = 120_000
