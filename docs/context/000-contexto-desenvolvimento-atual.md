# ADR-000: Contexto atual de desenvolvimento

## Contexto

Este ADR documenta o estado atual do projeto após a conclusão do pipeline inicial executável do DealFlow. Ele registra as decisões que mantêm a arquitetura existente e o comportamento real do sistema em operação.

A pasta `docs/adr` permanece como histórico de decisões arquiteturais. A pasta `docs/context` é o snapshot vivo do estado atual de desenvolvimento.

## Decisão

Manter este arquivo como registro de retomada ágil: últimas mudanças, diagnóstico atual e plano de próximo passo. Atualizar sempre que houver mudança de foco ou avanço significativo.

## Novas confirmações de arquitetura

- `main.py` é o composition root e orquestra as dependências sem introduzir camadas extras como Pipeline, Service ou UseCase.
- `listener` não deve gerenciar o ciclo de vida do cliente. Ele registra o handler e deixa o `main` controlar `client.start()` e `client.run_until_disconnected()`.
- `Rules` é exclusivamente um validador. `is_candidate(message)` retorna bool e não constrói `Deal`.
- `Parser` mantém a responsabilidade de normalizar a mensagem, extrair nome, preço, link e cupons e montar o `Deal` completo.
- O fluxo é: Telegram -> listener -> Rules -> Parser -> Repository/Google Sheets -> Sender.
- A planilha Google Sheets é a fonte de verdade e a persistência acontece antes do envio.
- Notificações privadas opcionais podem ser enviadas para um canal/grupo privado antes do envio público ao `TARGET_GROUP`.

## Estado atual do projeto

- `src/dealflow/main.py` já está implementado como orquestrador do fluxo e contém:
  - configuração de logging com `RotatingFileHandler` e `StreamHandler`;
  - criação de `TelegramClient`, `Rules`, `Parser`, `DealRepository` e `Sender`;
  - registro do handler de mensagem via `register_listener(client, process_message)`;
  - chamada `await client.start()` e `await client.run_until_disconnected()`;
  - função `run()` que executa `asyncio.run(main())` para compatibilidade com `uv run dealflow`.
- `src/dealflow/scraper/listener.py` agora registra apenas o evento em `register_listener(...)`.
  - Ele recebe o `TelegramClient` e um handler assíncrono e delega para `client.on(events.NewMessage(chats=SOURCE_GROUPS))`.
- `src/dealflow/filters/rules.py` é apenas validador.
  - `is_candidate(message)` retorna true se nome, preço e link estão presentes.
- `src/dealflow/scraper/parser.py` segue sendo responsável pela construção do `Deal`.
  - `build_deal(message, origem, keywords)` monta o deal completo.
  - `descricao` permanece a mensagem original; `extract_link()` usa a mensagem original e `extract_name()`/`extract_price()` usam a versão normalizada.
- `src/dealflow/annotation/models.py` mantém o contrato do `Deal`:
  - `nome`, `preco`, `cupom`, `data`, `link_item`, `link_cupom`, `descricao`, `origem`.
- `preco` continua como `str` no modelo.
  - a conversão para `float` ocorre apenas em `DealRepository.save()` antes de gravar no Sheets.
- `src/dealflow/storage/repository.py` usa `link_item` para deduplicação.
  - `exists(deal)` consulta a coluna `link_item` da planilha.
  - `save(deal)` grava a nova linha no Sheets.
- A ordem do fluxo atual é:
  - validar com `Rules.is_candidate()`;
  - construir `Deal` com `Parser.build_deal()`;
  - verificar duplicidade com `repository.exists(deal)`;
  - persistir no Sheets com `repository.save(deal)`;
  - enviar ao grupo com `sender.send(deal, message)`.
- `src/dealflow/bot/sender.py` foi aproveitado sem nova abstração.
  - tenta `forward_messages()` da mensagem original;
  - em caso de falha, usa `send_deal()` para enviar texto formatado.
- Falhas individuais são capturadas em `main.process_message()` com `logger.exception()`.
  - erros em uma mensagem não encerram o bot.
- O bot loga `DealFlow iniciado.` após iniciar o cliente Telegram.
- `get_sheet()` ainda é chamado separadamente em `exists()` e `save()`.
- A autenticação do Google Sheets depende de `GOOGLE_CLIENT_SECRET_FILE` e `GOOGLE_TOKEN_FILE`.
  - token inválido ou ausente pode acionar o fluxo OAuth.
- As keywords devem ser específicas e compostas.
  - cada string do JSON é tratada como substring independente.
  - termos muito genéricos podem gerar falsos positivos.
- A IA fica como evolução futura.
  - o pipeline atual deve tratar primeiro filtros baratos e determinísticos.
- Notificações privadas foram adicionadas como funcionalidade opcional.
  - podem ser habilitadas via configuração de ambiente (e.g., `PRIVATE_NOTIFICATION_GROUP`).
  - permitem validação ou filtro adicional antes do envio público ao `TARGET_GROUP`.

## Últimos commits relevantes

- `c6306be` — feat(notification): add private Telegram deal notifications
  - Implementa envio opcional de notificações privadas para deal aprovados.
- `4a7b345` — docs(notification): document optional private notifications
  - Documenta o comportamento e configuração das notificações privadas.
- `113295a` — test(telegram): improve dialog discovery and configuration validation
  - Melhora testes de descoberta de diálogos e validação de configuração Telegram.

## Sugestão de próximo passo

- Validar o comportamento das notificações privadas em ambiente real.
- Considerar otimizar `DealRepository` para reutilizar `get_sheet()` apenas depois do primeiro acesso.
- Analisar a taxa de verdadeiros positivos e falsos positivos das keywords configuradas.
- Avaliar a necessidade de um filtro de IA em cascata para casos não capturados pelas regras determinísticas.
- Manter o `main.py` como composition root e evitar abstrações adicionais até o MVP estar validado.

## Consequências

- Este arquivo atua como ponto de retomada para o pipeline atual e o comportamento operacional real.
- Ele reforça que a arquitetura escolhida é simples, com Google Sheets como fonte de verdade.
- Erros de evento não derrubam o bot, mas falhas de configuração ainda devem ser detectadas na inicialização.
