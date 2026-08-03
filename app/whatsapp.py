from playwright.sync_api import BrowserContext, Page

from . import config


def open_whatsapp(context: BrowserContext) -> Page:
    page = context.new_page()
    page.goto(config.WHATSAPP_URL)
    return page


def wait_for_login(page: Page) -> None:
    # Chat list only renders once logged in; QR canvas is shown otherwise.
    page.get_by_role("textbox", name="Search input textbox").wait_for(
        state="visible", timeout=config.LOGIN_TIMEOUT_MS
    )


def send_message(page: Page, contact_name: str, message: str) -> None:
    search_box = page.get_by_role("textbox", name="Search input textbox")
    search_box.click()
    search_box.fill(contact_name)

    page.get_by_role("listitem").filter(has_text=contact_name).first.click()

    message_box = page.get_by_role("textbox", name="Type a message")
    message_box.click()
    message_box.fill(message)
    message_box.press("Enter")


def screenshot(page: Page, name: str) -> None:
    page.screenshot(path=str(config.SCREENSHOTS_DIR / name))
