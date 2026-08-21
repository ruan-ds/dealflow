import asyncio

from dealflow.bot import get_client


async def main():
    async with get_client() as client:
        print("Grupos disponíveis:\n")

        me = await client.get_me()

        print(f"Seu nome: {me.first_name}")
        print(f"Seu username: {me.username}")
        print(f"Seu ID: {me.id}")

        async for dialog in client.iter_dialogs():
            if True:
                print(
                    f"Nome: {dialog.name}\n"
                    f"ID: {dialog.id}\n"
                    f"Tipo: {type(dialog.entity).__name__}\n"
                    "-------------------------"
                )


def test_telegram_dialogs():
    asyncio.run(main())

if __name__ == "__main__":
    test_telegram_dialogs()