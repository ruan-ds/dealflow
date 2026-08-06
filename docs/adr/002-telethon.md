# ADR-002: Biblioteca Telegram — Telethon

## Contexto

O projeto precisa interagir com o ecossistema Telegram para ler mensagens de grupos e encaminhar ofertas aprovadas. Há várias bibliotecas Python que oferecem essa integração.

## Decisão

Adotar a biblioteca `Telethon` como cliente para comunicação com o Telegram.

Motivos:

- Maturidade e estabilidade na comunidade Python;
- Suporta clientes de usuário e bots, facilitando testes e flexibilidade;
- Boa documentação e exemplos para leitura de grupos e envio de mensagens;

Referência de implementação: [src/dealflow/bot/client.py](src/dealflow/bot/client.py)

## Consequências

- Vantagens:
  - Permite autenticação baseada em contas ou bots;
  - Bom suporte a leitura de histórico e eventos em tempo real.
- Desvantagens:
  - Requer atenção ao gerenciamento de sessões e credenciais;
  - Dependência externa que precisa ser atualizada e monitorada.

- Mitigação: encapsular o cliente no módulo `bot` e fornecer testes/integração limitados para reduzir acoplamento.
