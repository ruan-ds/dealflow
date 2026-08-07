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

Essas mudanças são justificadas e documentadas em:

- [docs/adr/003-persistencia-google-sheets-oauth.md](docs/adr/003-persistencia-google-sheets-oauth.md)
- [docs/adr/004-integracao-telegram-telethon.md](docs/adr/004-integracao-telegram-telethon.md)
- [docs/adr/005-listener-telegram.md](docs/adr/005-listener-telegram.md)

### TODO

As próximas melhorias planejadas para o projeto são:

#### Finalizar a integração com Telegram

- implementar o listener de mensagens;
- definir e preencher `SOURCE_GROUPS` com os canais identificados;
- preparar o fluxo de recebimento de mensagens para o próximo estágio.

#### Criar execução e logging inicial

- Criar `main.py` como ponto de entrada;
- Configurar logger para debug e produção;
- Definir fluxo de inicialização dos módulos.

#### Implementar parser inicial de promoções

- Extrair preço, links e cupons de mensagens;
- Produzir entidades `Deal` consistentes;
- Manter parser expansível para novos formatos.

#### Adicionar persistência em Google Sheets

- Salvar promoções em planilha;
- Implementar camada de storage em `src/dealflow/storage/sheets.py`;
- Permitir inspeção manual dos registros.

#### Definir regras iniciais de filtragem

- Filtrar por palavra-chave e duplicidade;
- Bloquear ofertas irrelevantes;
- Identificar mensagens com dados insuficientes.

#### Criar testes básicos

- Testar parser e filtros;
- Cobrir transformação de mensagens em `Deal`;
- Garantir estabilidade de regras básicas.

#### Documentar CI e qualidade de código

- Adicionar Ruff e validação automática;
- Definir convenções de lint e análise estática.

#### Planejar migração futura de storage

- Preparar caminho para banco relacional;
- Isolar camada de storage para facilitar troca.

#### Criar exemplos e fixtures de desenvolvimento

- Exemplos de mensagens reais;
- Fixtures para parser e testes de integração.

### Sugestão

Estas melhorias podem ser implementadas de forma incremental, sem comprometer a arquitetura modular atual.

## Consequências

- Ajuda a priorizar trabalho prático para validar o MVP;
- Serve como ponto único de verdade para ideias e progresso;
- Mantém histórico quando itens forem promovidos a ADRs formais.
