# ADR-011: Pipeline inicial operacional do DealFlow

## Contexto

O projeto evoluiu do estado de validação de integração e parser para um pipeline inicial executável. O objetivo era montar um fluxo completo e contínuo que recebesse mensagens do Telegram, aplicasse filtros, construísse um `Deal`, verificasse duplicidade no Google Sheets, persistisse a promoção e a encaminhasse ao grupo de destino.

As decisões anteriores já tinham definido o Google Sheets como fonte de verdade de duplicidade e separado responsabilidades entre parser, regras, storage e envio. O novo passo foi consolidar essa arquitetura em um pipeline simples e operacional sem introduzir camadas intermediárias desnecessárias.

## Decisão

- Usar `main.py` como composition root do sistema, orquestrando diretamente:
  - `get_client()` para o Telegram;
  - `Rules` para validação;
  - `Parser` para construção de `Deal`;
  - `DealRepository` para deduplicação e persistência;
  - `Sender` para encaminhamento.
- Manter `src/dealflow/scraper/listener.py` como registrador de handler, sem responsabilidade pelo ciclo de vida do cliente ou pelo loop de execução.
- Fazer `Rules.is_candidate()` retornar apenas `bool`, mantendo-o exclusivamente como validador.
- Deixar a criação de `Deal` sob responsabilidade do `Parser.build_deal()`.
- Preservar `Deal.descricao` com a mensagem original e extrair `link_item` da mensagem original, enquanto nome e preço usam a versão normalizada.
- Garantir que `Deal.preco` permaneça como `str` no modelo e seja convertido para `float` apenas no `DealRepository.save()`.
- Verificar duplicidade com `DealRepository.exists()` antes de persistir e persistir antes de enviar.
- Implementar tratamento de erros por mensagem em `main.py`, com `logger.exception()` para falhas pontuais e continuidade do bot.
- Configurar logging rotativo com `dealflow.log`, backup de até três arquivos e `StreamHandler` para terminal.
- Ajustar o entrypoint para uso com `uv run dealflow`, expondo `run()` que roda `asyncio.run(main())`.

## Consequências

- Vantagens:
  - o pipeline inicial passou a ser executável e validado no ambiente real;
  - a arquitetura mantém a simplicidade e evita classes extras como `Pipeline` ou `Service`;
  - o Google Sheets permanece como fonte de verdade e garante persistência antes do envio;
  - o bot pode continuar rodando mesmo com falhas em mensagens individuais.

- Limitações:
  - a instância da planilha ainda é obtida em cada chamada de `get_sheet()`, sem cache;
  - `Rules` e `Parser` podem extrair dados semelhantes duas vezes, mas o custo é aceitável para o MVP;
  - o comportamento depende das credenciais e do token válido do Telegram e do Google Sheets.

- Impacto arquitetural:
  - `main.py` assume o papel de orquestrador sem acoplar lógica de domínio;
  - o `listener` passa a ser um componente de registro de evento;
  - a persistência e o envio permanecem separados, com o fluxo definido em ordem segura: deduplicar, salvar, enviar.

## Referências

- `src/dealflow/main.py`
- `src/dealflow/scraper/listener.py`
- `src/dealflow/filters/rules.py`
- `src/dealflow/scraper/parser.py`
- `src/dealflow/storage/repository.py`
- `src/dealflow/bot/sender.py`
- `docs/fluxo-persistencia-e-distribuicao.md`
- `docs/adr/009-google-sheets-fonte-verdade.md`
