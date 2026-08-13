from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


def authenticate(
    client_secret_file: Path,
    token_file: Path,
) -> Credentials:

    credentials = None

    if token_file.exists():
        credentials = Credentials.from_authorized_user_file(
            token_file,
            SCOPES,
        )

    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

        token_file.write_text(
            credentials.to_json(),
            encoding="utf-8",
        )

    # Não temos credenciais ou não foi possível renová-las.
    if not credentials or not credentials.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            client_secret_file,
            SCOPES,
        )

        credentials = flow.run_local_server(
            port=0,
        )

        token_file.write_text(
            credentials.to_json(),
            encoding="utf-8",
        )

    return credentials