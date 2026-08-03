from app.browser import launch_context
from app.whatsapp import open_whatsapp, screenshot, wait_for_login


def main() -> None:
    with launch_context() as context:
        page = open_whatsapp(context)
        wait_for_login(page)
        screenshot(page, "logged_in.png")


if __name__ == "__main__":
    main()
