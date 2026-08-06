import os
from datetime import datetime

from dotenv import load_dotenv
from zoneinfo import ZoneInfo


load_dotenv()


# Telegram
TELEGRAM_API_ID = os.getenv("TELEGRAM_API_ID")
TELEGRAM_API_HASH = os.getenv("TELEGRAM_API_HASH")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


# Google Sheets
GOOGLE_SHEETS_ID = os.getenv("GOOGLE_SHEETS_ID")
GOOGLE_SERVICE_ACCOUNT_FILE = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")


# Timezone
SAO_PAULO_TZ = ZoneInfo("America/Sao_Paulo")


def now_sp() -> datetime:
    """
    Retorna datetime atual no timezone de São Paulo.
    """
    return datetime.now(SAO_PAULO_TZ)