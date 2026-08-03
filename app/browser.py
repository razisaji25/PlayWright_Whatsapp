from contextlib import contextmanager

from playwright.sync_api import sync_playwright

from . import config


@contextmanager
def launch_context():
    config.STATE_DIR.mkdir(parents=True, exist_ok=True)
    config.DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)
    config.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.HEADLESS)

        storage_state = (
            str(config.STORAGE_STATE_PATH)
            if config.STORAGE_STATE_PATH.exists()
            else None
        )
        context = browser.new_context(
            storage_state=storage_state,
            accept_downloads=True,
        )

        try:
            yield context
        finally:
            context.storage_state(path=str(config.STORAGE_STATE_PATH))
            browser.close()
