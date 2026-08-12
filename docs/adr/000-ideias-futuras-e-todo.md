# ADR-000: Ideias futuras e TODO

## Contexto

Este arquivo reúne ideias, backlog e tarefas de documentação que devem orientar decisões e próximos passos do projeto. Segue o padrão de ADRs do repositório: títulos numerados, seções `Contexto`, `Decisão` e `Consequências`.

## Decisão

Manter um ADR-000 vivo com itens curtos e acionáveis. Priorizar esclarecimento arquitetural e tarefas que ajudam a validar o MVP.

### Funcionalidades já implementadas

O projeto já possui uma base funcional para a camada de ingestão:

#### Integração inicial com Google Sheets

- persistência funcional do MVP via Google Sheets;
- autenticação por OAuth 2.0 com reutilização automática do `token.json`;
- camada de storage separada em autenticação e acesso à planilha.

#### Integração inicial com Telegram

- integração inicial com o Telegram via Telethon;
- autenticação via `TELEGRAM_API_ID` e `TELEGRAM_API_HASH`.

#### Cliente Telegram encapsulado

- cliente Telegram encapsulado em [src/dealflow/bot/client.py](src/dealflow/bot/client.py);
- configuração centralizada para a criação do cliente.

#### Validação de conexão e descoberta de fontes

- validação de conexão e listagem de grupos/canais acessíveis;
- identificação de fontes de promoções para uso futuro em `SOURCE_GROUPS`.

#### Listener de mensagens validado

- listener executado com sucesso em ambiente real;
- captura de mensagens provenientes de múltiplos grupos/canais configurados;
- armazenamento de exemplos reais em `tests/fixtures/messages.txt` para uso futuro no parser.

#### Sessão persistente do Telethon

- sessão persistente criada em `dealflow.session`;
- suporte ao fluxo de primeiro login e reuso da sessão.

#### Parser inicial validado

- parser inicial implementado em [src/dealflow/scraper/parser.py](src/dealflow/scraper/parser.py);
- regras de aprovação progressivas definidas em [src/dealflow/filters/rules.py](src/dealflow/filters/rules.py);
- palavras-chave carregadas por configuração externa em [src/dealflow/config/config.py](src/dealflow/config/config.py);
- dataset de mensagens versionável criado em `tests/fixtures/messages.txt` para análise e testes;
- arquitetura de validação em cascata definida para separar aprovação e extração;
- decisão documentada de usar IA para extração futura de cupons;
- verificação de duplicidade de `Deal` por `link_item` implementada e coberta por testes unitários e de integração.

#### Pipeline inicial operacional

- `main.py` passou a ser o ponto de composição do sistema, conectando `Telegram`, `Rules`, `Parser`, `DealRepository` e `Sender`;
- `src/dealflow/scraper/listener.py` foi ajustado para apenas registrar o handler de mensagens, deixando o ciclo de vida do cliente no `main`;
- `Rules.is_candidate()` foi refinado para ser exclusivamente um validador booleano;
- `Parser.build_deal()` permanece responsável pela construção do `Deal` completo;
- o fluxo agora verifica duplicidade, persiste o `Deal` no Google Sheets e somente depois envia a promoção ao grupo destino;
- `DealRepository.save()` mantém a ordem das colunas e converte preço e data para o formato de armazenamento;
- logging rotativo foi configurado com `dealflow.log` para acompanhar execução e erros sem encerrar o bot;
- o bot opera em loop contínuo e trata erros de mensagem individual sem derrubar o processo.

#### Persistência e distribuição funcionais

- `DealRepository.save()` implementado para persistir `Deal` no Google Sheets com conversão de preço, data e ordem de colunas alinhada ao modelo;
- o campo `enviado` foi removido do modelo e da persistência;
- `src/dealflow/bot/sender.py` implementado para encaminhar mensagens ao grupo de destino, com fallback para envio estruturado de `Deal` quando o forward nativo não for possível;
- testes de integração validaram tanto o fluxo de persistência quanto o envio real do sender.

Essas mudanças são justificadas e documentadas em:

- [docs/adr/003-persistencia-google-sheets-oauth.md](docs/adr/003-persistencia-google-sheets-oauth.md)
- [docs/adr/004-integracao-telegram-telethon.md](docs/adr/004-integracao-telegram-telethon.md)
- [docs/adr/005-listener-telegram.md](docs/adr/005-listener-telegram.md)
- [docs/adr/007-parser-validacao-cascata.md](docs/adr/007-parser-validacao-cascata.md)
- [docs/adr/008-parser-estrategia-cascata-e-ia-cupons.md](docs/adr/008-parser-estrategia-cascata-e-ia-cupons.md)

### TODO

As próximas melhorias planejadas para o projeto são:

#### Documentar CI e qualidade de código

- Adicionar Ruff e validação automática;
- Definir convenções de lint e análise estática.

#### Planejar migração futura de storage

- Preparar caminho para banco relacional;
- Isolar camada de storage para facilitar troca.

### Sugestão

Estas melhorias podem ser implementadas de forma incremental, sem comprometer a arquitetura modular atual.

## Consequências

- Ajuda a priorizar trabalho prático para validar o MVP;
- Serve como ponto único de verdade para ideias e progresso;
- Mantém histórico quando itens forem promovidos a ADRs formais.
