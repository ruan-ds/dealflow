from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


def authenticate(
    client_secret_file: Path,
    token_file: Path,
):
    credentials = None

    if token_file.exists():
        credentials = Credentials.from_authorized_user_file(
            token_file,
            SCOPES,
        )

    if not credentials or not credentials.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            client_secret_file,
            SCOPES,
        )

        credentials = flow.run_local_server(
            port=0
        )

        token_file.write_text(
            credentials.to_json()
        )

    return credentials