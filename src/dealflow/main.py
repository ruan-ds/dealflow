import asyncio
import logging
from logging.handlers import RotatingFileHandler

from telethon.tl.custom.message import Message

from dealflow.bot.client import get_client
from dealflow.bot.sender import Sender
from dealflow.config import KEYWORDS
from dealflow.filters.rules import Rules
from dealflow.scraper.listener import register_listener
from dealflow.scraper.parser import Parser
from dealflow.storage.repository import DealRepository


LOG_FILE = "dealflow.log"

logger = logging.getLogger(__name__)


def configure_logging() -> None:
    handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5_000_000,
        backupCount=3,
        encoding="utf-8",
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    handler.setFormatter(formatter)

    logging.basicConfig(
        level=logging.INFO,
        handlers=[
            handler,
            logging.StreamHandler(),
        ],
    )


async def main() -> None:
    configure_logging()

    client = get_client()
    rules = Rules()
    parser = Parser()
    repository = DealRepository()
    sender = Sender(client)

    async def process_message(message: Message) -> None:
        try:
            text = message.text

            if not text:
                return

            if not rules.is_candidate(text):
                return

            chat = await message.get_chat()

            deal = parser.build_deal(
                message=text,
                origem=chat.title,
                keywords=KEYWORDS,
            )

            if deal is None:
                return

            if repository.exists(deal):
                return

            repository.save(deal)

            await sender.send(
                deal,
                message,
            )

        except Exception:
            logger.exception("Erro ao processar mensagem")

    register_listener(
        client,
        process_message,
    )

    await client.start()

    logger.info("DealFlow iniciado.")

    await client.run_until_disconnected()


def run() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    run()