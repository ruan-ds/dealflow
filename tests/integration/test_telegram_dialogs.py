import asyncio

from dealflow.bot import get_client


async def main():
    async with get_client() as client:
        print("Grupos disponíveis:\n")

        async for dialog in client.iter_dialogs():
            if dialog.is_group or dialog.is_channel:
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