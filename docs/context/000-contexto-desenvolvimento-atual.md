# ADR-000: Contexto atual de desenvolvimento

## Contexto

Este ADR documenta o estado de desenvolvimento imediato do projeto, com foco na evolução recente do parser, testes e no próximo ciclo de implementação.

A pasta `docs/adr` permanece como histórico de decisões arquiteturais. A pasta `docs/context` é o snapshot vivo do estado atual de desenvolvimento.

## Decisão

Manter este arquivo como registro de retomada ágil: últimas mudanças, diagnóstico atual e plano de próximo passo. Atualizar sempre que houver mudança de foco ou avanço significativo.

## Últimos commits relevantes

- `24a7aa5` — feat(repository): add deal duplication checking
  - Adiciona verificação de duplicidade no repositório usando a planilha Google Sheets como fonte de verdade.
  - Implementa `DealRepository.exists` em `src/dealflow/storage/repository.py`.
- `9c41622` — docs(repository): document Google Sheets as duplication source of truth
  - Documenta a importância de usar a planilha para evitar registros duplicados.
- `04575b8` — test(repository): add deal duplication coverage
  - Adiciona cobertura de testes para a lógica de duplicidade do repositório.

## Áreas de foco atuais

- `parser`: refinamento da normalização e das funções `extract_link`, `extract_price` e extração de cupons em `src/dealflow/scraper/parser.py`.
- `cupons`: separação entre extração local de cupom e validação externa de IA em `src/dealflow/scraper/ai_coupon_parser.py`.
- `testes`: validação de comportamento do parser via `tests/integration/test_parser.py`.
- `telegram`: integração inicial do cliente Telethon em `src/dealflow/bot/client.py`, com listener e handlers ainda em evolução.
- `sender`: módulo `src/dealflow/bot/sender.py` ainda não implementado, sendo o próximo passo crítico para encaminhamento de promoções ao grupo de destino.
- `persistência`: camada Google Sheets em `src/dealflow/storage/` e repositório em `src/dealflow/storage/repository.py`, agora com verificação de duplicidade de deals.

## Estado atual do projeto

- `normalize()` é o responsável pela normalização de Markdown e espaços. A normalização de Markdown não deve ser presumida dentro de `extract_link()`.
- `extract_link()` já trata links em Markdown e URLs brutas. Ele limpa sufixos como `(Anúncio)` e remove apenas a pontuação final que não faz parte da URL, preservando caracteres internos válidos como `?`, `,`, `[`, `*`, etc.
- `extract_price()` retorna strings brasileiras de preço e só reconhece valores precedidos por `R$` ou `RS`. A expressão remove espaços antes da busca e normaliza milhares removendo pontos, preservando a vírgula decimal.
- A base de dados de preço permanece `str` no modelo `Deal`, pois o destino inicial é a planilha e não há necessidade de conversão numérica imediata.
- O parser detecta corretamente casos como `R$ 1.277` sem capturar textos posteriores como `HDR400`, porque a regex exige o prefixo monetário antes da sequência numérica.
- A extração de cupons aceita tanto `Cupom` quanto `Cupons`, com regex local apropriada, e está separada da normalização geral. Isso garante extração de formatos como `🪙 Cupom: **`SOAMAZON`**`, `**Cupom:** `SOAMAZON``, `CUPOM: **`LIMPA20`**` e múltiplos cupons em uma linha.
- A falha `google.genai.errors.ServerError: 500 INTERNAL` foi identificada como um problema externo de serviço IA e não como falha do parser local.
- Os testes `tests/integration/test_parser.py` cobrem normalização, extração de nome, preço, link, casos com e sem cupom, cupom em maiúsculas, linha de cupom vazia e ausência de dados obrigatórios.
- O repositório atualmente verifica duplicidade de `Deal` usando a coluna `link_item` na planilha Google Sheets.

## Sugestão de próximo passo

Próximo plano: concretizar o fluxo de persistência e encaminhamento de promoções.

- Implementar `src/dealflow/bot/sender.py` para enviar promoções aprovadas ao `TARGET_GROUP` do Telegram.
- Integrar o envio ao pipeline de ingestão: listener -> validação -> parser -> deduplicação -> envio.
- Salvar na planilha Google Sheets apenas promoções únicas aprovadas pelo repositório.
- Atualizar `src/dealflow/storage/repository.py` para suportar inserção e marcação de `Deal` como enviado, se necessário.
- Criar testes de integração que validem envio e registro na planilha como fluxo completo.

## Consequências

- Este arquivo atua como ponto de retomada imediato e deve ser atualizado sempre que o foco de implementação mudar.
- Ele complementa a pasta `docs/adr` com um estado corrente do desenvolvimento, incluindo decisões de curto prazo.
- A sugestão de próximo passo orienta o desenvolvimento para um fluxo completo de captura, processamento e distribuição de promoções.
