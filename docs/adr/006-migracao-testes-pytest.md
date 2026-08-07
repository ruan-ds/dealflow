# ADR-006: Migração dos testes para pytest

## Contexto

Com o avanço da estrutura do projeto e a introdução de novos fluxos de integração, a organização dos testes precisava ser revisada. O objetivo era tornar a suíte mais consistente, facilitando a execução de testes unitários e integrados e deixando a base mais preparada para futuras validações automatizadas.

Nesse cenário, os testes existentes foram reorganizados para pytest, com foco em clareza, isolamento e execução mais simples.

## Decisão

Migrar a suíte de testes do projeto para pytest e separar claramente testes unitários e testes integrados.

Os principais pontos da decisão foram:

- padronizar a execução dos testes via `pytest`;
- separar testes de integração, como os relacionados ao Telegram e ao listener, dos testes de unidade;
- manter o fluxo de validação alinhado com a evolução do projeto;
- facilitar a adição futura de testes para parser, filtros e persistência.

Referências de implementação:

- [tests/test_telegram.py](tests/test_telegram.py)
- [tests/test_telegram_dialogs.py](tests/test_telegram_dialogs.py)
- [tests/integration/test_listener.py](tests/integration/test_listener.py)

## Consequências

- Vantagens:
  - a execução dos testes ficou mais simples e padronizada;
  - a separação entre testes unitários e integrados melhora a compreensão e a manutenção;
  - a estrutura passa a ser mais escalável para novas validações.

- Limitações:
  - alguns testes ainda dependem de ambiente real, como autenticação e acesso ao Telegram;
  - a suíte precisa continuar evoluindo conforme novas camadas do projeto forem implementadas.

- Impacto arquitetural:
  - a base de testes ficou mais organizada e preparada para sustentar o crescimento do projeto.
