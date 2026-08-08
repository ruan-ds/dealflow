# ADR-000: Contexto atual de desenvolvimento

## Contexto

Este ADR documenta o estado de desenvolvimento imediato do projeto. É um ponto de retomada rápido, focado nas últimas áreas mexidas, nos commits recentes e no status atual do fluxo de implementação.

A pasta `docs/adr` permanece como histórico de decisões arquiteturais. A pasta `docs/context` é o snapshot vivo do estado atual do desenvolvimento.

## Decisão

Manter este arquivo como o registro de retomada de trabalho: últimas mudanças, áreas ativas e sugestão de próximo passo. Atualizar sempre que houver um avanço significativo ou mudança de foco.

## Últimos commits relevantes

- `46c85d0` — feat(parser): implement deal message parsing pipeline
  - Alterações em `src/dealflow/scraper/parser.py`, `src/dealflow/filters/rules.py`, `src/dealflow/config/config.py`, `src/dealflow/bot/client.py` e arquivos relacionados.
  - Inclui melhoria do pipeline de parsing e filtragem de mensagens.
- `546f35d` — docs(parser): document parser architecture and decisions
  - Atualiza ADRs existentes, incluindo `docs/adr/000-ideias-futuras-e-todo.md`, `docs/adr/007-parser-validacao-cascata.md` e `docs/adr/008-parser-estrategia-cascata-e-ia-cupons.md`.
- `4a9d1f7` — test(parser): add parser validation and integration tests
  - Adiciona `tests/integration/test_parser.py` e `tests/fixtures/messages.txt`.

## Áreas de foco atuais

- `parser`: implementação e robustez do parser em `src/dealflow/scraper/parser.py`.
- `filtros`: regras de validação em cascata em `src/dealflow/filters/rules.py`.
- `configuração`: centralização de variáveis e paths em `src/dealflow/config/config.py`.
- `telegram`: integração inicial via `Telethon` em `src/dealflow/bot/client.py`, `src/dealflow/bot/handlers.py` e `src/dealflow/scraper/listener.py`.
- `persistência`: Google Sheets por OAuth em `src/dealflow/storage/` e definição de `repository` para desacoplamento.
- `testes`: validação de parser e integração com fixtures reais.

## Estado atual do projeto

- O parser já está implementado, mas ainda precisa de maior cobertura de formatos reais.
- A validação em cascata foi consolidada como filtro principal antes da extração.
- A coleta de mensagens via Telegram tem base inicial; o listener e o fluxo de ingestão ainda precisam ser integrados de forma mais completa.
- A persistência em Google Sheets está documentada e isolada em uma camada de storage.
- A base de testes está evoluindo para suportar validações de parser e integração.

## Sugestão de próximo passo

A partir do histórico total de ADRs e do estado atual, a próxima ação mais valiosa é:

- Consolidar o fluxo end-to-end de ingestão de mensagens:
  - garantir que o listener capture mensagens reais;
  - aplicar validação em cascata;
  - rodar o parser sobre mensagens aprovadas;
  - persistir os resultados no repositório/Google Sheets.

Se você indicar outro próximo passo, este arquivo deverá ser atualizado para refletir essa prioridade explicitamente.

## Consequências

- Este arquivo serve como guia de retomada imediata e deve ser mantido atualizado sempre que o foco mudar.
- Ele complementa a pasta `docs/adr` ao fornecer uma visão prática do que está em andamento agora.
- A sugestão de próximo passo deve ser reavaliada após cada ciclo de desenvolvimento ou revisão de progresso.
