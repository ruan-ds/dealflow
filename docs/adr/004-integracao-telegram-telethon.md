# ADR-004: Integração inicial com o Telegram via Telethon

## Contexto

Para avançar no fluxo de ingestão de promoções, era necessário validar a comunicação com o Telegram e confirmar que a conta autenticada tinha acesso às fontes de conteúdo. O projeto precisava de uma base inicial para leitura de mensagens, mapeamento de grupos e canais e preparação da integração futura com o listener e o encaminhamento de ofertas.

A implementação inicial foi feita com a biblioteca Telethon, que passou a ser usada para autenticação via `TELEGRAM_API_ID` e `TELEGRAM_API_HASH`, criação do cliente Telegram no módulo `bot/client.py` e validação do fluxo de login com sessão persistente (`dealflow.session`).

## Decisão

Adotar o Telethon como biblioteca principal para a integração inicial com o Telegram.

Os pontos principais da decisão foram:

- usar `TELEGRAM_API_ID` e `TELEGRAM_API_HASH` como configuração mínima de autenticação;
- criar o módulo [src/dealflow/bot/client.py](src/dealflow/bot/client.py) para encapsular a criação do cliente Telegram;
- validar o fluxo completo de primeiro login, autenticação por código e criação de sessão persistente;
- criar testes para verificar a conexão com o Telegram e listar grupos e canais acessíveis;
- preparar a base para a implementação futura de listener, parser e encaminhamento para o grupo alvo.

Referências de implementação:

- [src/dealflow/bot/client.py](src/dealflow/bot/client.py)
- [tests/test_telegram.py](tests/test_telegram.py)
- [tests/test_telegram_dialogs.py](tests/test_telegram_dialogs.py)

## Consequências

- Vantagens:
  - a comunicação com o Telegram foi validada com sucesso;
  - foi possível identificar fontes de promoções e mapear canais disponíveis;
  - a camada de ingestão passou a ter uma base funcional para evolução;
  - o fluxo de autenticação ficou mais claro e testável.

- Limitações:
  - a integração ainda está em fase inicial e não implementa listener, parser ou encaminhamento completo;
  - o mapeamento de fontes ainda depende da definição final de `SOURCE_GROUPS`.

- Impacto arquitetural:
  - a estrutura do projeto passou a contar com uma base real para receber a implementação do listener e a posterior integração com a lógica de negócio.
