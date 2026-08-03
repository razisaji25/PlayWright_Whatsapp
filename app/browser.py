from contextlib import contextmanager

from playwright.sync_api import sync_playwright

from . import config


@contextmanager
def launch_context():
    config.STATE_DIR.mkdir(parents=True, exist_ok=True)
    config.DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)
    config.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        # WhatsApp Web's session relies on IndexedDB (not just cookies/localStorage),
        # so a persistent profile dir is required to stay logged in across runs.
        context = p.chromium.launch_persistent_context(
            str(config.BROWSER_PROFILE_DIR),
            headless=config.HEADLESS,
            accept_downloads=True,
        )

        try:
            yield context
        finally:
            context.close()
