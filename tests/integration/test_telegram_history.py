from dealflow.bot import get_client
from dealflow.config import SOURCE_GROUPS


LIMIT = 100


async def collect_messages():
    client = get_client()

    print("Coletando mensagens...\n")

    async with client:
        for group_id in SOURCE_GROUPS:
            print("=" * 60)

            entity = await client.get_entity(group_id)

            print(f"Grupo: {entity.title}")
            print(f"ID: {group_id}")
            print("=" * 60)

            messages = []

            async for message in client.iter_messages(
                entity,
                limit=LIMIT,
            ):
                if not message.text:
                    continue

                messages.append(message)

            for message in reversed(messages):
                print(
                    f"""
Data: {message.date}
ID: {message.id}

{message.text}

{"-" * 60}
"""
                )


if __name__ == "__main__":
    import asyncio

    asyncio.run(collect_messages())