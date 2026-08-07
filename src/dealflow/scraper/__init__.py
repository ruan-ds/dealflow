from telethon import events

from dealflow.bot.client import get_client
from dealflow.config import SOURCE_GROUPS


async def start_listener() -> None:
    client = get_client()

    @client.on(events.NewMessage(chats=SOURCE_GROUPS))
    async def handler(event):
        message = event.message

        print("=" * 50)
        print(f"Grupo: {event.chat.title}")
        print(f"Data: {message.date}")
        print(message.text)
        print("=" * 50)

    await client.start()

    print("Scraper iniciado...")

    await client.run_until_disconnected()