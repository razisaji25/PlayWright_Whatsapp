from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

STATE_DIR = BASE_DIR / "state"
DOWNLOADS_DIR = BASE_DIR / "downloads"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

BROWSER_PROFILE_DIR = STATE_DIR / "browser_profile"

WHATSAPP_URL = "https://web.whatsapp.com"

HEADLESS = False
LOGIN_TIMEOUT_MS = 120_000

REPORT_HASHTAG = "#HourlyReport"

# Site code used in the report filename, per WhatsApp group.
GROUP_SITE_CODES = {
    "INTERNAL HRS-B4 / HO": "AGM",
    "Produksi Per-jam BRE": "BRE",
}

GDRIVE_OAUTH_CLIENT_PATH = STATE_DIR / "oauth.json"
GDRIVE_TOKEN_PATH = STATE_DIR / "gdrive_token.json"
GDRIVE_FOLDER_ID = "14dt4Hav2bTuz6sZqUIrm6OrQwVq33U5e"
