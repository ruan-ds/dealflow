import logging

from telethon import TelegramClient
from telethon.tl.custom.message import Message

from dealflow.annotation import Deal
from dealflow.config import TARGET_GROUP

logger = logging.getLogger(__name__)


class Sender:
    def __init__(self, client: TelegramClient):
        self.client = client

    async def send_deal(self, deal: Deal) -> None:
        await self.client.send_message(
            TARGET_GROUP,
            self._format_deal(deal),
        )

    async def send(
        self,
        deal: Deal,
        original_message: Message,
    ) -> None:
        try:
            await self.client.forward_messages(
                TARGET_GROUP,
                original_message,
            )
        except Exception as exc:
            logger.warning(
                "Não foi possível encaminhar a mensagem original: %s",
                exc,
            )

            await self.send_deal(deal)

    def _format_deal(self, deal: Deal) -> str:
        return (
            f"**{deal.nome}**\n\n"
            f"💰 Preço: {deal.preco}\n"
            f"🎟️ Cupom: {deal.cupom or 'Não informado'}\n"
            f"🔗 Produto: {deal.link_item}\n"
            f"🔗 Cupom: {deal.link_cupom or 'Não informado'}\n"
            f"📝 Descrição: {deal.descricao}\n"
            f"📅 Data: {deal.data.strftime('%d/%m/%Y %H:%M')}\n"
            f"📢 Origem: {deal.origem}"
        )