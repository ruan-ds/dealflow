import gspread

from dealflow.config import (
    GOOGLE_CLIENT_SECRET_FILE,
    GOOGLE_TOKEN_FILE,
    GOOGLE_SHEETS_ID,
)

from .auth import authenticate


def get_sheet():
    credentials = authenticate(
        GOOGLE_CLIENT_SECRET_FILE,
        GOOGLE_TOKEN_FILE,
    )

    client = gspread.authorize(credentials)

    spreadsheet = client.open_by_key(
        GOOGLE_SHEETS_ID
    )

    return spreadsheet.sheet1