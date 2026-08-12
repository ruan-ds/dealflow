from collections.abc import Awaitable, Callable

from telethon import TelegramClient, events
from telethon.tl.custom.message import Message

from dealflow.config import SOURCE_GROUPS


async def register_listener(
    client: TelegramClient,
    handler: Callable[[Message], Awaitable[None]],
) -> None:
    @client.on(events.NewMessage(chats=SOURCE_GROUPS))
    async def on_message(event):
        await handler(event.message)