# ADR-000: Contexto atual de desenvolvimento

## Contexto

Este ADR documenta o estado de desenvolvimento imediato do projeto, com foco na evolução recente do parser, testes e no próximo ciclo de implementação.

A pasta `docs/adr` permanece como histórico de decisões arquiteturais. A pasta `docs/context` é o snapshot vivo do estado atual de desenvolvimento.

## Decisão

Manter este arquivo como registro de retomada ágil: últimas mudanças, diagnóstico atual e plano de próximo passo. Atualizar sempre que houver mudança de foco ou avanço significativo.

## Últimos commits relevantes

- `aa3ebb0` — fix(parser): refine price link and coupon extraction
  - Ajustes em `src/dealflow/scraper/parser.py` e nas regras de extração para suportar URLs limpas, valores monetários em string e cupom contínuo.
- `edf5c9d` — docs(parser): document AI coupon extraction
  - Documenta a separação entre extração local de cupons e fallback/consulta externa de IA.
- `7faad73` — test(parser): expand extraction and integration coverage
  - Amplia cobertura de `tests/integration/test_parser.py` para normalização, preço, link, cupons e construção de deals.

## Áreas de foco atuais

- `parser`: refinamento da normalização e das funções `extract_link`, `extract_price` e extração de cupons em `src/dealflow/scraper/parser.py`.
- `cupons`: separação entre extração local de cupom e validação externa de IA em `src/dealflow/scraper/ai_coupon_parser.py`.
- `testes`: validação de comportamento do parser via `tests/integration/test_parser.py`.
- `telegram`: integração inicial do cliente Telethon em `src/dealflow/bot/client.py`, com listener e handlers ainda em evolução.
- `sender`: módulo `src/dealflow/bot/sender.py` ainda não implementado, apontado como próximo passo estratégico.
- `persistência`: camada Google Sheets em `src/dealflow/storage/` e repositório em `src/dealflow/storage/repository.py`.

## Estado atual do projeto

- `normalize()` é o responsável pela normalização de Markdown e espaços. A normalização de Markdown não deve ser presumida dentro de `extract_link()`.
- `extract_link()` já trata links em Markdown e URLs brutas. Ele limpa sufixos como `(Anúncio)` e remove apenas a pontuação final que não faz parte da URL, preservando caracteres internos válidos como `?`, `,`, `[`, `*`, etc.
- `extract_price()` retorna strings brasileiras de preço e só reconhece valores precedidos por `R$` ou `RS`. A expressão remove espaços antes da busca e normaliza milhares removendo pontos, preservando a vírgula decimal.
- A base de dados de preço permanece `str` no modelo `Deal`, pois o destino inicial é a planilha e não há necessidade de conversão numérica imediata.
- O parser detecta corretamente casos como `R$ 1.277` sem capturar textos posteriores como `HDR400`, porque a regex exige o prefixo monetário antes da sequência numérica.
- A extração de cupons aceita tanto `Cupom` quanto `Cupons`, com regex local apropriada, e está separada da normalização geral. Isso garante extração de formatos como `🪙 Cupom: **`SOAMAZON`**`, `**Cupom:** `SOAMAZON``, `CUPOM: **`LIMPA20`**` e múltiplos cupons em uma linha.
- A falha `google.genai.errors.ServerError: 500 INTERNAL` foi identificada como um problema externo de serviço IA e não como falha do parser local.
- Os testes `tests/integration/test_parser.py` cobrem normalização, extração de nome, preço, link, casos com e sem cupom, cupom em maiúsculas, linha de cupom vazia e ausência de dados obrigatórios.

## Sugestão de próximo passo

Próximo plano: implementar o fluxo de saída de promoções aprovadas e registrar os resultados no Google Sheets.

- Completar `src/dealflow/bot/sender.py` para enviar as promoções selecionadas ao grupo de destino configurado.
- Integrar o envio com a lógica de seleção do pipeline (listener -> validação -> parser -> envio).
- Garantir persistência das promoções aprovadas no Google Sheets via `src/dealflow/storage/repository.py`.
- Validar este fluxo com testes de integração que cobrem envio e registro de promoções.

## Consequências

- Este arquivo atua como ponto de retomada imediato e deve ser atualizado sempre que o foco de implementação mudar.
- Ele complementa a pasta `docs/adr` com um estado corrente do desenvolvimento, incluindo decisões de curto prazo.
- A sugestão de próximo passo orienta o desenvolvimento para um fluxo completo de captura, processamento e distribuição de promoções.
