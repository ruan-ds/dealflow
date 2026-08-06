import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from zoneinfo import ZoneInfo


load_dotenv()


def get_required_path(value: str | None) -> Path:
    if not value:
        raise EnvironmentError(
            "Caminho obrigatório não configurado."
        )

    return Path(value)


# Telegram
TELEGRAM_API_ID: str | None = os.getenv("TELEGRAM_API_ID")
TELEGRAM_API_HASH: str | None = os.getenv("TELEGRAM_API_HASH")
TELEGRAM_BOT_TOKEN: str | None = os.getenv("TELEGRAM_BOT_TOKEN")


# Google Sheets
GOOGLE_SHEETS_ID: str | None = os.getenv("GOOGLE_SHEETS_ID")

GOOGLE_TOKEN_FILE: Path = get_required_path(
    os.getenv("GOOGLE_TOKEN_FILE"))

GOOGLE_CLIENT_SECRET_FILE: Path = get_required_path(
    os.getenv("GOOGLE_CLIENT_SECRET_FILE"))


# Timezone
SAO_PAULO_TZ = ZoneInfo("America/Sao_Paulo")


def now_sp() -> datetime:
    """
    Retorna datetime atual no timezone de São Paulo.
    """
    return datetime.now(SAO_PAULO_TZ)