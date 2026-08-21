import json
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

def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise EnvironmentError(
            f"Variável de ambiente '{name}' não configurada."
        )

    return value


# Telegram
TELEGRAM_API_ID: int = int(os.getenv("TELEGRAM_API_ID") or "0")
TELEGRAM_API_HASH: str = get_required_env("TELEGRAM_API_HASH")
TELEGRAM_BOT_TOKEN: str | None = os.getenv("TELEGRAM_BOT_TOKEN")

NOTIFICATION_CHAT: int | None = (
    int(os.getenv("NOTIFICATION_CHAT"))
    if os.getenv("NOTIFICATION_CHAT")
    else None
)
TARGET_GROUP: int = int(os.getenv("TARGET_GROUP") or "0")
SOURCE_GROUPS: list[int] = [
    int(group.strip())
    for group in os.getenv("SOURCE_GROUPS", "").split(",")
    if group.strip()
]


# Google

GOOGLE_GEMINI_API_KEY: str = get_required_env("GOOGLE_GEMINI_API_KEY")

GOOGLE_GEMINI_MODEL: str = get_required_env("GOOGLE_GEMINI_MODEL")

GOOGLE_SHEETS_ID: str = get_required_env("GOOGLE_SHEETS_ID")

GOOGLE_TOKEN_FILE: Path = get_required_path(
    os.getenv("GOOGLE_TOKEN_FILE"))

GOOGLE_CLIENT_SECRET_FILE: Path = get_required_path(
    os.getenv("GOOGLE_CLIENT_SECRET_FILE"))


# Palavras-chave do usuário
KEYWORDS_PATH: Path = get_required_path(
    os.getenv("KEYWORDS_PATH"))

with KEYWORDS_PATH.open(encoding="utf-8") as file:
    KEYWORDS: list[str] | None = json.load(file)["keywords"]


# Timezone
SAO_PAULO_TZ = ZoneInfo("America/Sao_Paulo")


def now_sp() -> datetime:
    """
    Retorna datetime atual no timezone de São Paulo.
    """
    return datetime.now(SAO_PAULO_TZ)