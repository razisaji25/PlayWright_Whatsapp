from . import config
from .browser import launch_context
from .gdrive import upload_file
from .whatsapp import (
    download_report_image,
    find_latest_hashtag_message,
    open_chat,
    open_whatsapp,
    scroll_to_latest_message,
    wait_for_login,
)


def process_chat(page, chat_name: str, site_code: str) -> None:
    open_chat(page, chat_name)
    page.wait_for_timeout(1000)
    scroll_to_latest_message(page)
    page.wait_for_timeout(500)

    message = find_latest_hashtag_message(page)
    if message is None:
        print(f"No message with {config.REPORT_HASHTAG} found in '{chat_name}'.")
        return

    path = download_report_image(page, message, site_code)
    print(f"Saved: {path}")

    link = upload_file(path)
    print(f"Uploaded to Google Drive: {link}")


def main() -> None:
    with launch_context() as context:
        page = open_whatsapp(context)
        wait_for_login(page)

        for chat_name, site_code in config.GROUP_SITE_CODES.items():
            process_chat(page, chat_name, site_code)


if __name__ == "__main__":
    main()
