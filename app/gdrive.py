from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

from . import config

SCOPES = ["https://www.googleapis.com/auth/drive.file"]


def _get_credentials() -> Credentials:
    credentials = None
    if config.GDRIVE_TOKEN_PATH.exists():
        credentials = Credentials.from_authorized_user_file(
            str(config.GDRIVE_TOKEN_PATH), SCOPES
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(config.GDRIVE_OAUTH_CLIENT_PATH), SCOPES
            )
            credentials = flow.run_local_server(port=0)
        config.GDRIVE_TOKEN_PATH.write_text(credentials.to_json())

    return credentials


def _get_service():
    return build("drive", "v3", credentials=_get_credentials())


def upload_file(path: Path, folder_id: str = config.GDRIVE_FOLDER_ID) -> str:
    service = _get_service()
    metadata = {"name": path.name, "parents": [folder_id]}
    media = MediaFileUpload(str(path), resumable=True)
    file = (
        service.files()
        .create(body=metadata, media_body=media, fields="id, webViewLink")
        .execute()
    )
    return file["webViewLink"]
