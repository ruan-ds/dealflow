# ADR-002: Lista de arquivos e estado atual

## Contexto

Este ADR lista literalmente os arquivos chave do projeto que são relevantes para entender o fluxo de ingestão, filtragem, parser, persistência e envio.

O objetivo é ter um resumo direto do estado atual desses arquivos antes de decidir como conectar `main`, listener, parser, repository e sender.

## Arquivos listados

1. `src/dealflow/main.py`
   - Implementado como composition root do pipeline.
   - Estado atual: orquestra `TelegramClient`, `Rules`, `Parser`, `DealRepository` e `Sender`, registra o listener, processa mensagens e gerencia logging.

2. `src/dealflow/scraper/listener.py`
   - Define `register_listener()`.
   - Recebe o `TelegramClient` e um handler assíncrono.
   - Registra `events.NewMessage(chats=SOURCE_GROUPS)` e delega o processamento para o handler.
   - Estado atual: não inicia o cliente nem executa `run_until_disconnected()`; deixa o ciclo de vida para `main.py`.

3. `src/dealflow/bot/client.py`
   - Define `get_client()`.
   - Retorna `TelegramClient(SESSION_NAME, TELEGRAM_API_ID, TELEGRAM_API_HASH)`.
   - Estado atual: inicialização básica do Telethon sem parâmetros adicionais de sessão.

4. `src/dealflow/bot/handlers.py`
   - Não existe atualmente no repositório.
   - Estado atual: sem handlers definidos, logo não há lógica de eventos externos além do listener.

5. `src/dealflow/filters/rules.py`
   - Define a classe `Rules`.
   - Possui métodos `match_keyword()`, `match_price()`, `match_link()` e `is_candidate()`.
   - Recebe `message: str` e devolve:
     - `match_keyword()` -> `str | None` (nome encontrado)
     - `match_price()` -> `str | None` (preço encontrado)
     - `match_link()` -> `str | None` (link encontrado)
     - `is_candidate()` -> `bool` (indica se a mensagem é candidata)
   - Estado atual: filtro está baseado em normalização do parser e apenas valida a presença de nome, preço e link.

6. `src/dealflow/scraper/parser.py`
   - Define a classe `Parser`.
   - Implementa `normalize()`, `extract_name()`, `extract_price()`, `extract_link()` e `build_deal()`.
   - `normalize()` remove Markdown, emojis e normaliza espaços/linhas.
   - `extract_price()` busca apenas valores com `R$` ou `RS`, retorna string com pontos removidos e vírgula decimal preservada.
   - `extract_link()` extrai URLs em Markdown ou brutas, limpa sufixo `(Anúncio)` e retira pontuação final apropriada.
   - `build_deal()` usa `extract_coupons_from_message()` e monta `Deal` com `nome`, `preco`, `cupom`, `data`, `link_item`, `descricao` e `origem`.
   - Estado atual: parser gera `Deal` completo com base na mensagem bruta e keywords.

7. `src/dealflow/storage/repository.py`
   - Define `DealRepository`.
   - `exists(deal)` verifica duplicidade buscando `link_item` na planilha Google Sheets.
   - `save(deal)` insere nova linha na planilha usando `sheet.append_row(...)`.
   - Estado atual: repositório já implementa exist-check e gravação.

8. `src/dealflow/storage/sheets.py`
   - Define `get_sheet()`.
   - Autentica via OAuth usando `authenticate(GOOGLE_CLIENT_SECRET_FILE, GOOGLE_TOKEN_FILE)`.
   - Autoriza com `gspread` e retorna `spreadsheet.sheet1`.
   - Estado atual: interface simples de leitura/escrita de planilha.

9. `src/dealflow/annotation/models.py`
   - Define `Deal` como dataclass.
   - Campos: `nome`, `preco`, `cupom`, `data`, `link_item`, `link_cupom`, `descricao`, `origem`.
   - Estado atual: `Deal` não inclui campo `enviado`; contrato atual é mínimo para parser/repository/send.

10. `src/dealflow/bot/sender.py`
    - Define classe `Sender`.
    - Implementa `send_deal(deal)` para enviar mensagem formatada ao `TARGET_GROUP`.
    - Implementa `send(deal, original_message)` que tenta encaminhar a mensagem original e, em caso de erro, envia texto formatado.
    - Estado atual: sender está implementado e pronto para uso com `TelegramClient`.

## Observações

- A lista acima é literal e descreve o estado atual de cada arquivo.
- O próximo passo recomenda usar essa base para conectar `main.py` ao listener, parser, repository e sender.
- `src/dealflow/bot/handlers.py` não existe e pode ser omitido ou criado conforme a arquitetura final.

## Conteúdo dos arquivos

### `src/dealflow/main.py`

```python

```

### `src/dealflow/scraper/listener.py`

```python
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
```

### `src/dealflow/bot/client.py`

```python
from telethon import TelegramClient

from dealflow.config import (
    TELEGRAM_API_HASH,
    TELEGRAM_API_ID,
)

SESSION_NAME = "dealflow"


def get_client() -> TelegramClient:
    return TelegramClient(
        SESSION_NAME,
        TELEGRAM_API_ID,
        TELEGRAM_API_HASH,
    )
```

### `src/dealflow/bot/handlers.py`

- Não existe no repositório atual.

### `src/dealflow/filters/rules.py`

```python
from dealflow.annotation.models import Deal
from dealflow.scraper import Parser
from dealflow.config import KEYWORDS


class Rules:
    def __init__(self):
        self.keywords = KEYWORDS
        self.parser = Parser()

    def match_keyword(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_name(
            normalized,
            self.keywords,
        )

    def match_price(self, message: str) -> float | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_price(normalized)

    def match_link(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_link(normalized)

    def is_candidate(
        self,
        *,
        message: str,
        data,
        origem: str,
    ) -> Deal | None:
        name = self.match_keyword(message)
        price = self.match_price(message)
        link = self.match_link(message)

        if name is None or price is None or link is None:
            return None

        return Deal(
            nome=name,
            preco=price,
            cupom=None,
            data=data,
            link_item=link,
            link_cupom=None,
            descricao=message,
            origem=origem,
        )
```

### `src/dealflow/scraper/parser.py`

```python
import re

from .ai_coupon_parser import (
    extract_coupons_from_message
)
from dealflow.annotation import Deal
from dealflow.config import now_sp


class Parser:
    def normalize(self, text: str) -> str:
        text = text.lower()

        # remove markdown telegram
        text = re.sub(r"[*_~`]", "", text)

        # remove emojis
        text = re.sub(
            r"[\U00010000-\U0010ffff]",
            "",
            text,
            flags=re.UNICODE,
        )

        # normaliza espaços sem destruir linhas
        text = re.sub(r"[ \t]+", " ", text)

        # limpa linhas vazias excessivas
        text = re.sub(r"\n\s*\n+", "\n\n", text)

        return text.strip()

    def extract_name(
        self,
        text: str,
        keywords: list[str],
    ) -> str | None:
        for line in text.splitlines():
            line = line.strip()

            if not line:
                continue

            for keyword in keywords:
                if keyword.lower() in line:
                    return line

        return None


    def extract_price(self, text: str) -> str | None:
        text = re.sub(r"\s+", "", text)

        match = re.search(
            r"r(?:\$|s)([\d.,]+)",
            text,
            flags=re.IGNORECASE,
        )

        if not match:
            return None

        return match.group(1).replace(".", "")


    def extract_link(self, text: str) -> str | None:
        markdown_match = re.search(
            r"\[https?://[^\]]+\]\((https?://[^)]+)\)",
            text,
        )

        if markdown_match:
            return markdown_match.group(1)

        match = re.search(
            r"https?://\S+",
            text,
        )

        if not match:
            return None

        link = match.group(0)

        link = re.sub(
            r"\(anuncio\).*",
            "",
            link,
            flags=re.IGNORECASE,
        )

        return link.rstrip(
            ".,;:!?)]}>`*_"
        )

    def build_deal(
        self,
        *,
        message: str,
        origem: str,
        keywords: list[str],
    ) -> Deal | None:
        normalized = self.normalize(message)

        nome = self.extract_name(
            normalized,
            keywords,
        )

        preco = self.extract_price(normalized)

        link = self.extract_link(message)

        cupons = extract_coupons_from_message(message)
        cupom = ", ".join(cupons) if cupons else None

        if nome is None or preco is None or link is None:
            return None

        return Deal(
            nome=nome,
            preco=preco,
            cupom=cupom,
            data=now_sp(),
            link_item=link,
            link_cupom=None,
            descricao=message,
            origem=origem,
        )
```

### `src/dealflow/storage/repository.py`

```python
from dealflow.annotation import Deal

from .sheets import get_sheet


class DealRepository:
    def exists(self, deal: Deal) -> bool:
        sheet = get_sheet()

        link_column = sheet.find("link_item").col
        links = sheet.col_values(link_column)

        return deal.link_item in links

    def save(self, deal: Deal) -> None:
        sheet = get_sheet()

        sheet.append_row([
            deal.nome,
            float(deal.preco.replace(",", ".")),
            deal.cupom,
            deal.data.strftime("%d/%m/%Y %H:%M"),
            deal.link_item,
            deal.link_cupom,
            deal.descricao,
            deal.origem,
        ])
```

### `src/dealflow/storage/sheets.py`

```python
import gspread

from dealflow.config import (
    GOOGLE_CLIENT_SECRET_FILE,
    GOOGLE_TOKEN_FILE,
    GOOGLE_SHEETS_ID,
)

from .auth import authenticate


def get_sheet():
    credentials = authenticate(
        GOOGLE_CLIENT_SECRET_FILE,
        GOOGLE_TOKEN_FILE,
    )

    client = gspread.authorize(credentials)

    spreadsheet = client.open_by_key(
        GOOGLE_SHEETS_ID
    )

    return spreadsheet.sheet1
```

### `src/dealflow/annotation/models.py`

```python
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Deal:
    nome: str
    preco: str
    cupom: str | None
    data: datetime
    link_item: str
    link_cupom: str | None
    descricao: str
    origem: str
```

### `src/dealflow/bot/sender.py`

```python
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
```
