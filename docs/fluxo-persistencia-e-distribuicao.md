# Fluxo de persistência e distribuição

## Objetivo

Documentar o fluxo funcional já implementado para persistir `Deal` no Google Sheets e encaminhá-lo ao grupo de destino do Telegram.

## Etapas

1. A mensagem é recebida pelo listener.
2. O sistema aplica os filtros de validação e o parser transforma o conteúdo em um `Deal`.
3. O `DealRepository` verifica duplicidade usando `link_item` contra o Google Sheets.
4. Se a promoção for nova, o `DealRepository.save()` grava o registro na planilha.
5. O `Sender` encaminha a promoção ao grupo de destino.

## Regras de persistência

- `Deal.data` permanece como `datetime` no modelo.
- O repository converte a data para o formato `DD/MM/AAAA HH:MM` no armazenamento.
- O preço é mantido como `str` no modelo e convertido para `float` no repository para persistência numérica na planilha.
- O campo `enviado` foi removido do modelo e da persistência.

## Regras de envio

- O sender tenta primeiro o encaminhamento nativo com `forward_messages()`.
- Se isso falhar, executa um fallback com `send_deal()` e monta uma mensagem estruturada com os campos principais do `Deal`.
