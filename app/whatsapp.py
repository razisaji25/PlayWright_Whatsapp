import re
from datetime import datetime
from pathlib import Path

from playwright.sync_api import BrowserContext, Locator, Page

from . import config


def open_whatsapp(context: BrowserContext) -> Page:
    page = context.new_page()
    page.goto(config.WHATSAPP_URL)
    return page


def get_search_box(page: Page) -> Locator:
    # WhatsApp Web clears this element's aria-label once it has a value, so
    # name-based role lookup only works before the first search. data-tab="3"
    # stays constant, so use that instead.
    return page.locator('[role="textbox"][data-tab="3"]')


def wait_for_login(page: Page) -> None:
    # Chat list only renders once logged in; QR canvas is shown otherwise.
    get_search_box(page).wait_for(state="visible", timeout=config.LOGIN_TIMEOUT_MS)


def send_message(page: Page, contact_name: str, message: str) -> None:
    search_box = get_search_box(page)
    search_box.click()
    search_box.fill(contact_name)

    page.get_by_role("row").filter(has_text=contact_name).first.click()

    message_box = page.get_by_role("textbox", name="Type a message")
    message_box.click()
    message_box.fill(message)
    message_box.press("Enter")


def screenshot(page: Page, name: str) -> None:
    page.screenshot(path=str(config.SCREENSHOTS_DIR / name))


def open_chat(page: Page, chat_name: str) -> None:
    search_box = get_search_box(page)
    search_box.click()
    search_box.fill(chat_name)
    page.get_by_role("row").filter(has_text=chat_name).first.click()
    page.get_by_role("textbox", name="Type a message").wait_for(state="visible")


def scroll_to_latest_message(page: Page) -> None:
    page.get_by_test_id("conversation-panel-messages").evaluate(
        "el => { el.scrollTop = el.scrollHeight; }"
    )


def find_latest_hashtag_message(
    page: Page, hashtag: str = config.REPORT_HASHTAG
) -> Locator | None:
    # Every message bubble carries data-pre-plain-text="[H:MM, D/M/YYYY] Sender: ".
    # DOM order is oldest -> newest, so the last match is the most recent one.
    matches = page.locator("[data-pre-plain-text]", has_text=hashtag)
    count = matches.count()
    if count == 0:
        return None
    return matches.nth(count - 1)


def parse_message_timestamp(message: Locator) -> datetime:
    pre_plain_text = message.get_attribute("data-pre-plain-text") or ""
    match = re.match(
        r"\[(\d{1,2}):(\d{2}),\s*(\d{1,2})/(\d{1,2})/(\d{4})\]", pre_plain_text
    )
    if not match:
        raise ValueError(f"Could not parse timestamp from: {pre_plain_text!r}")
    hour, minute, day_or_month, month_or_day, year = (
        int(part) for part in match.groups()
    )
    # WhatsApp Web renders this as D/M/YYYY for the id-ID locale.
    day, month = day_or_month, month_or_day
    return datetime(year, month, day, hour, minute)


def shift_for(dt: datetime) -> str:
    start_s1 = dt.replace(hour=6, minute=30, second=0, microsecond=0)
    end_s1 = dt.replace(hour=18, minute=0, second=0, microsecond=0)
    return "S1" if start_s1 <= dt < end_s1 else "S2"


def download_report_image(page: Page, message: Locator, site_code: str) -> Path:
    timestamp = parse_message_timestamp(message)
    shift = shift_for(timestamp)
    filename_stem = f"{timestamp:%Y%m%d}{shift}_SITE{site_code}"

    message.locator("img").first.click()
    download_button = page.get_by_role("button", name=re.compile("download", re.I))
    download_button.wait_for(state="visible")

    with page.expect_download() as download_info:
        download_button.click()
    download = download_info.value

    target_path = config.DOWNLOADS_DIR / f"{filename_stem}.jpg"
    download.save_as(str(target_path))

    page.keyboard.press("Escape")
    return target_path
