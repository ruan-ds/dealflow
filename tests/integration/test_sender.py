import pytest

from dealflow.annotation import Deal
from dealflow.bot import get_client, Sender
from dealflow.config import now_sp


SOURCE_GROUP = -1003032777723

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_sender_forward_last_message():
    client = get_client()

    async with client:
        messages = await client.get_messages(
            SOURCE_GROUP,
            limit=1,
        )

        assert messages

        original_message = messages[0]

        deal = Deal(
            nome="Teste Sender",
            preco="100",
            cupom=None,
            data=now_sp(),
            link_item="https://example.com/teste",
            link_cupom=None,
            descricao="Teste do Sender",
            origem="teste",
        )

        sender = Sender(client)

        await sender.send(
            deal=deal,
            original_message=original_message,
        )