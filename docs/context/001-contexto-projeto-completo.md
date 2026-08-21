# ADR-001: Contexto completo do projeto

## Contexto

Este ADR documenta a árvore geral do projeto e explica brevemente os principais arquivos, módulos e objetivos. Ele deve ajudar na recuperação de contexto e no entendimento rápido da estrutura do repositório.

A pasta `docs/adr` contém o histórico de decisões arquiteturais. Este arquivo deve permanecer como um guia estrutural do estado atual do código.

## Estrutura principal do projeto

- `pyproject.toml`
  - Configuração do projeto Python, dependências e scripts de build/test.
- `README.md`
  - Visão geral do projeto e instruções de uso.
- `keywords.json`
  - Lista de palavras-chave usadas pelo parser e filtros.
- `.env` / `.env.example`
  - Modelo de variáveis de ambiente para autenticação e configuração do projeto.
- `dealflow.session`
  - Arquivo de sessão do Telethon para reutilização de login Telegram.

## Módulos principais em `src/dealflow`

- `__init__.py`
  - Marca o pacote `dealflow` como módulo Python.
- `main.py`
  - Ponto de entrada do aplicativo.
  - Implementa a composição das dependências, o loop assíncrono, o registro do listener, o tratamento de mensagens e o logging.

### `config`

- `config.py`
  - Centraliza o carregamento de configurações e paths.
  - Gera valores para Google Sheets, Telegram e keywords.
  - Exige variáveis de ambiente obrigatórias como `TELEGRAM_API_HASH`, `GOOGLE_SHEETS_ID`, `KEYWORDS_PATH` e `GOOGLE_TOKEN_FILE`.

### `storage`

- `auth.py`
  - Implementa autenticação OAuth 2.0 para Google Sheets.
- `sheets.py`
  - Interfaces com a API de Google Sheets para leitura e escrita.
- `repository.py`
  - Abstrai a persistência de dados, isolando a implementação da camada de storage.
  - Atualmente verifica duplicidade de `Deal` com base em `link_item` na planilha.

### `bot`

- `client.py`
  - Encapsula a criação e configuração do cliente Telethon.
- `handlers.py`
  - Define funções de tratamento de mensagens/eventos do Telegram.
- `sender.py`
  - Encaminha promoções ao grupo de destino e realiza, opcionalmente, notificações privadas pela Bot API do Telegram.

### `scraper`

- `listener.py`
  - Captura mensagens do Telegram em tempo real ou histórico.
- `parser.py`
  - Extrai campos relevantes de mensagens capturadas, como nome, preço, link e descrição.
- `ai_coupon_parser.py`
  - Isola a extração de linhas e cupons utilizando a camada de IA local/externa.

### `filters`

- `rules.py`
  - Define regras de validação em cascata para aprovar mensagens antes do parser.

### `annotation`

- `models.py`
  - Define os modelos de dados usados no projeto, incluindo `Deal`.
  - `Deal.preco` é atualmente `str`, alinhado ao destino em planilha.

## Testes e fixtures

- `tests/fixtures/messages.txt`
  - Exemplo de mensagens reais coletadas do Telegram para testes de parser.
- `tests/integration/test_google.py`
  - Valida integração com Google Sheets.
- `tests/integration/test_listener.py`
  - Valida fluxo de coleta do listener de Telegram.
- `tests/integration/test_parser.py`
  - Valida o parser e as regras de extração de promoções.
- `tests/integration/test_telegram_dialogs.py`
  - Valida leitura de diálogos/grupos Telegram.
- `tests/integration/test_telegram_history.py`
  - Valida leitura de histórico do Telegram.
- `tests/integration/test_telegram.py`
  - Testes adicionais do Telegram.
- `tests/unit/`
  - Pasta reservada para testes unitários.

## Decisões arquiteturais chave

- Uso de Google Sheets como armazenamento MVP e isolamento da camada de persistência.
- Integração com Telegram via Telethon, com sessão persistente e cliente encapsulado.
- Listener de mensagens separado do parser e dos filtros.
- Validação em cascata para descartar mensagens não relevantes antes de extrair dados.
- Parser inicial focado em campos essenciais e preservação da mensagem original.
- Extração de cupons isolada da normalização geral para manter robustez de formatos diversos.

## Observações importantes

- A pasta `docs/adr` é o histórico de decisão e deve ser consultada para entender o raciocínio por trás de cada escolha.
- A pasta `docs/context` deve ser atualizada constantemente com o estado de desenvolvimento e o próximo passo sugerido.
- O arquivo `000-contexto-desenvolvimento-atual.md` é o ponto de entrada para retomada rápida, enquanto `001-contexto-projeto-completo.md` serve como guia estrutural.

## Consequências

- Facilita a retomada de desenvolvimento após pausas.
- Ajuda outros colaboradores ou chats de IA a entenderem a organização e os pontos de foco do projeto.
- Mantém o histórico de decisões separado do estado atual de implementação.
