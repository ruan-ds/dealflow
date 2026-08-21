# Fluxo de persistência e distribuição

## Objetivo

Documentar o fluxo funcional já implementado para persistir `Deal` no Google Sheets, encaminhá-lo ao grupo de destino do Telegram e, opcionalmente, notificar o usuário por mensagem privada.

## Etapas

1. A mensagem é recebida pelo listener;
2. O sistema valida a mensagem com `Rules.is_candidate()`;
3. O `Parser` transforma a mensagem válida em um `Deal` completo;
4. O `DealRepository` verifica duplicidade usando `link_item` no Google Sheets;
5. Se o `Deal` for novo, o repository o persiste com `save()`;
6. O `Sender` tenta encaminhar a mensagem original ao grupo de destino;
7. Se o encaminhamento falhar, o `Sender` envia uma mensagem estruturada como fallback;
8. Se `TELEGRAM_BOT_TOKEN` e `NOTIFICATION_CHAT` estiverem configurados, o `Sender` envia uma notificação privada resumida pela Bot API.

## Composição do pipeline

- `main.py` é a raiz do pipeline e controla o ciclo de vida do cliente Telegram;
- o `listener` registra apenas o handler de eventos, sem iniciar o cliente nem manter o loop;
- `Rules` é um validador booleano, sem construir `Deal`;
- `Parser.build_deal()` é responsável por montar o `Deal` a partir de `message`, `origem` e `keywords`;
- `DealRepository.exists()` consulta o Google Sheets para deduplicação antes de qualquer persistência;
- `DealRepository.save()` grava o `Deal` na planilha antes do envio.

## Regras de persistência

- `Deal.data` permanece como `datetime` no modelo;
- o repository converte a data para o formato `DD/MM/AAAA HH:MM` no armazenamento;
- o preço é mantido como `str` no modelo e convertido para `float` no repository para persistência numérica na planilha;
- o campo `enviado` foi removido do modelo e da persistência;
- o Google Sheets é a fonte de verdade para promoções processadas.

## Regras de envio

- o sender tenta primeiro o encaminhamento nativo com `forward_messages()`;
- se isso falhar, executa um fallback com `send_deal()` e monta uma mensagem estruturada com os campos principais do `Deal`;
- erros individuais de envio ou processamento são registrados e não derrubam o bot;
- a falha da Bot API é registrada sem interromper o processamento principal;
- a ausência de `NOTIFICATION_CHAT` ou `TELEGRAM_BOT_TOKEN` apenas desabilita a notificação privada.

## Configuração da notificação privada

- `TELEGRAM_BOT_TOKEN` é o token do bot criado pelo BotFather;
- `NOTIFICATION_CHAT` é opcional e deve conter o ID pessoal do usuário que receberá as notificações;
- antes de usar o recurso, o usuário deve iniciar uma conversa privada com o bot usando `/start`;
- `SOURCE_GROUPS` contém os IDs dos canais e grupos monitorados, separados por vírgula e sem espaços;
- `TARGET_GROUP` continua sendo o destino do encaminhamento feito pelo Telethon.

Sem `NOTIFICATION_CHAT`, o DealFlow continua monitorando, filtrando, persistindo e publicando promoções normalmente, sem enviar notificações privadas.
