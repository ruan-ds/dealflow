# ADR-012: Notificação privada opcional pela Bot API do Telegram

## Contexto

O DealFlow já utiliza uma sessão do Telethon para monitorar os canais e grupos definidos em `SOURCE_GROUPS`, aplicar `Rules`, construir promoções com `Parser`, evitar duplicidades no `DealRepository` e encaminhar promoções para `TARGET_GROUP`.

Foi adicionada uma notificação privada para informar o usuário quando uma promoção é enviada. O recurso usa um bot criado pelo BotFather e a Bot API do Telegram, sem substituir o encaminhamento realizado pelo Telethon. O usuário precisa iniciar uma conversa privada com o bot usando `/start` para que o bot possa enviar mensagens.

A identificação dos diálogos disponíveis foi feita pelo teste de integração `tests/integration/test_telegram_dialogs.py`, que exibe nome, ID e tipo das entidades. Esse levantamento permite separar os IDs de `SOURCE_GROUPS`, `TARGET_GROUP` e `NOTIFICATION_CHAT`.

## Decisão

- Manter a responsabilidade da notificação dentro de `Sender`.
- Preservar `main.py` como composition root do fluxo, sem adicionar lógica específica de notificação ao orquestrador.
- Continuar usando o Telethon para encaminhar a mensagem original para `TARGET_GROUP`.
- Usar a Bot API com `TELEGRAM_BOT_TOKEN` para enviar ao `NOTIFICATION_CHAT` uma mensagem resumida contendo nome, preço, origem e link do produto.
- Manter o fallback existente: se o encaminhamento nativo falhar, enviar uma mensagem formatada pelo Telethon.
- Considerar `NOTIFICATION_CHAT` opcional. Sem `NOTIFICATION_CHAT` ou `TELEGRAM_BOT_TOKEN`, a notificação privada fica desabilitada e o fluxo principal continua funcionando.
- Registrar falhas da Bot API sem interromper o processamento das promoções.
- Manter a execução em ambiente real por um período de observação antes de novas mudanças, acompanhando falhas de API, encaminhamento e eventuais efeitos colaterais.

## Configuração

```env
TELEGRAM_BOT_TOKEN=""
NOTIFICATION_CHAT=
SOURCE_GROUPS=
TARGET_GROUP=
```

`SOURCE_GROUPS` deve conter os IDs dos canais e grupos monitorados, separados por vírgula e sem espaços. `TARGET_GROUP` é o grupo de publicação pelo Telethon. `NOTIFICATION_CHAT` deve conter o ID pessoal do destinatário e pode ficar ausente.

## Consequências

- Vantagens:
  - o usuário recebe um resumo privado sem alterar o fluxo de publicação;
  - o encaminhamento e a notificação usam mecanismos independentes;
  - falhas na Bot API não derrubam o bot;
  - a funcionalidade pode ser desativada removendo `NOTIFICATION_CHAT`.

- Limitações:
  - o bot precisa ter uma conversa iniciada pelo usuário com `/start`;
  - a integração depende de um token válido e de acesso à Bot API;
  - a observação em ambiente real ainda é necessária para identificar limites, falhas de rede e efeitos colaterais.

- Impacto arquitetural:
  - `Sender` passa a concentrar o envio ao grupo e a notificação opcional;
  - `main.py` e o fluxo de processamento de promoções permanecem inalterados;
  - a notificação é uma capacidade adicional, não uma dependência obrigatória do sistema.

## Referências

- [src/dealflow/bot/sender.py](src/dealflow/bot/sender.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)
- [src/dealflow/main.py](src/dealflow/main.py)
- [tests/integration/test_telegram_dialogs.py](tests/integration/test_telegram_dialogs.py)
- [docs/fluxo-persistencia-e-distribuicao.md](docs/fluxo-persistencia-e-distribuicao.md)
