from telethon import TelegramClient

from dealflow.config import (
    TELEGRAM_API_HASH,
    TELEGRAM_API_ID,
)

SESSION_NAME = "dealflow"


def get_client() -> TelegramClient:
    return TelegramClient(
        SESSION_NAME,
        TELEGRAM_API_ID,
        TELEGRAM_API_HASH,
    )