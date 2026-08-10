# ADR-010: Validação de duplicidade de deals por `link_item`

## Contexto

O projeto já definiu que o Google Sheets é a fonte de verdade para promoções processadas, conforme documentado em [ADR-009](docs/adr/009-google-sheets-fonte-verdade.md).

Para garantir que um `Deal` não seja persistido duas vezes, foi implementada uma validação explícita de duplicidade no repositório de deals, baseada no campo `link_item`.

## Decisão

- Implementar `DealRepository.exists()` para verificar duplicidade diretamente na planilha.
- Usar `link_item` como identificador único persistente durante a consulta ao Google Sheets.
- Validar a funcionalidade de forma isolada com testes unitários que reproduzem a lógica de busca por `link_item` sem dependências do Google Sheets.
- Validar a funcionalidade de ponta a ponta com testes de integração em `tests/integration/test_repository.py`, confirmando que `exists()` retorna `True` para um link existente na planilha e `False` para um link inexistente.
- Integrar essa validação ao fluxo de processamento antes de persistir um novo `Deal`.

## Consequências

- Vantagens:
  - garante que promoções já registradas não sejam duplicadas;
  - fortalece o papel do Google Sheets como fonte de verdade;
  - permite testar a regra de negócio isoladamente e em ambiente real.

- Limitações:
  - a implementação depende do `link_item` estar consistente entre parsing e planilha;
  - a verificação em planilha cria uma dependência operacional no armazenamento Google Sheets.

- Impacto arquitetural:
  - o repositório passa a ser o guardião da duplicidade;
  - o fluxo de ingestão mantém a separação entre filtros, parser e persistência;
  - a regra de negócio de duplicidade é documentada como extensão natural do ADR-009.
