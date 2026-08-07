# ADR-005: Listener de Telegram para coleta de mensagens

## Contexto

Depois da validação da integração inicial com o Telegram, o projeto precisou avançar para a etapa de coleta de mensagens reais. Para isso, foi necessário desenvolver um listener capaz de ler mensagens de grupos e canais configurados, com suporte a múltiplas fontes e integração direta com o cliente Telethon já estabelecido.

A necessidade central foi garantir que o projeto conseguisse capturar anúncios em tempo real, preservando metadados básicos como origem, data, conteúdo, preços, cupons e links.

## Decisão

Implementar um listener de mensagens no fluxo de ingestão do projeto, com suporte a grupos de origem configuráveis e validação em ambiente real.

Os principais pontos da decisão foram:

- usar o cliente Telethon já configurado para capturar mensagens dos grupos e canais de origem;
- introduzir suporte a `SOURCE_GROUPS` e preparar a configuração de `TARGET_GROUP`;
- executar o listener em ambiente real com múltiplas fontes simultâneas;
- armazenar mensagens reais recebidas em uma fixture local (`tests/fixtures/messages.txt`) para uso futuro no parser.

Referências de implementação:

- [src/dealflow/scraper/listener.py](src/dealflow/scraper/listener.py)
- [tests/integration/test_listener.py](tests/integration/test_listener.py)

## Consequências

- Vantagens:
  - a coleta de mensagens foi validada com sucesso em ambiente real;
  - o fluxo de ingestão passou a ter uma base funcional para a próxima etapa de processamento;
  - as mensagens capturadas podem ser usadas como entrada para parser e filtragem.

- Limitações:
  - o listener ainda não implementa o processamento completo das mensagens capturadas;
  - o passo seguinte é interpretar, filtrar e encaminhar os anúncios.

- Impacto arquitetural:
  - a camada de ingestão ficou pronta para receber a próxima fase de parser e integração com o restante do fluxo de negócio.
