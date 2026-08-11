import pytest

from dealflow.annotation import Deal
from dealflow.bot import get_client, Sender
from dealflow.config import now_sp


@pytest.mark.anyio
async def test_sender_send_deal():
    client = get_client()

    async with client:
        sender = Sender(client)

        deal = Deal(
            nome="Teste Sender Estruturado",
            preco="1277,50",
            cupom="TESTE20",
            data=now_sp(),
            link_item="https://example.com/produto",
            link_cupom="https://example.com/cupom",
            descricao="Teste real do envio estruturado pelo Sender.",
            origem="teste unitário",
        )

        await sender.send_deal(deal)