import asyncio

from dealflow.bot.client import get_client


async def main():
    async with get_client() as client:
        print("Conectado!")

        me = await client.get_me()

        print(me.username)
        print(me.first_name)


def test_telegram_connection():
    asyncio.run(main())