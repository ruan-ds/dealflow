# DealFlow

## Sobre o projeto

O DealFlow é um sistema de automação criado para coletar, filtrar e distribuir promoções relevantes encontradas em grupos e canais do Telegram.

A ideia surgiu de um problema simples: acompanhar diversos grupos de promoções manualmente é ineficiente. Grande parte das ofertas recebidas não são relevantes para todos os usuários, e encontrar uma boa oportunidade exige muito tempo filtrando mensagens repetidas, produtos fora do interesse ou promoções pouco vantajosas.

O objetivo do DealFlow é criar um fluxo automatizado capaz de identificar promoções baseado em critérios personalizados, armazenar informações importantes e encaminhar apenas ofertas relevantes.

---

## Motivação

Grupos de promoções possuem um grande volume de mensagens diariamente. Apesar de existirem muitas oportunidades, também existe muito ruído:

- produtos fora do interesse do usuário;
- promoções repetidas;
- mensagens sem informações suficientes;
- cupons inválidos;
- links sem contexto;
- ofertas que expiram rapidamente.

O DealFlow busca resolver isso criando uma camada inteligente entre os grupos de origem e o grupo final de ofertas.

Fluxo planejado:

Grupos Telegram
|
v
Coleta de mensagens
|
v
Extração de informações
|
v
Filtro baseado em interesses
|
v
Armazenamento
|
v
Distribuição das melhores ofertas

---

## Objetivos

### MVP

A primeira versão tem como objetivo:

- Monitorar grupos e canais do Telegram;
- Capturar mensagens relacionadas a promoções;
- Extrair informações relevantes;
- Filtrar ofertas indesejadas;
- Registrar promoções encontradas;
- Encaminhar promoções aprovadas para um grupo próprio.

---

## Arquitetura inicial

Estrutura planejada:

```
dealflow/

src/
└── dealflow/
├── main.py
│
├── annotation/
│ └── models.py
│
├── config/
│ └── config.py
│
├── bot/
│
├── scraper/
│
├── filters/
│
├── storage/
│
└── utils/

```

---

## Componentes

### Annotation

Responsável por representar os dados utilizados pelo sistema.

Atualmente possui o modelo principal: `Deal`.

Representa uma promoção:

```python
@dataclass
class Deal:
    nome: str
    valor: float
    cupom: str | None
    data: datetime
    link_item: str
    link_cupom: str | None
    descricao: str
    origem: str
    id: str | None = None
    enviado: bool = False
```

### Config

Responsável por centralizar configurações e variáveis de ambiente.

Informações planejadas:

- credenciais Telegram;
- configuração do grupo destino;
- identificação da planilha;
- credenciais Google Sheets;
- timezone padrão.
  O sistema utiliza o horário de São Paulo para manter consistência nas datas das promoções.

### Bot

Responsável pela comunicação com o Telegram.

Responsabilidades:

- autenticação;
- leitura de mensagens;
- envio de promoções aprovadas;
- comandos administrativos.
  Tecnologia escolhida: Telethon.

### Scraper

Responsável pela coleta e interpretação das mensagens.

Responsabilidades futuras:

- identificar produtos;
- encontrar preços;
- extrair links;
- detectar cupons;
- limpar textos.

### Filters

Camada responsável por decidir se uma promoção deve ser enviada.

Possíveis critérios:

- palavras-chave;
- categorias de interesse;
- valor máximo/mínimo;
- lojas permitidas;
- remoção de duplicados.

### Storage

Responsável pela persistência dos dados.

A primeira versão utilizará Google Sheets por ser:

- gratuito;
- simples de consultar;
- fácil de visualizar;
- suficiente para o MVP.

---

## Tecnologias utilizadas

### Linguagem

- Python

### Gerenciamento

- uv

### Qualidade de código

- Ruff

### Telegram

- Telethon

### Persistência

- Google Sheets API
- gspread

### Configuração

- python-dotenv

### Parsing

- BeautifulSoup
- regex

---

## Dependências atuais

```
beautifulsoup4
google-auth
gspread
python-dotenv
regex
ruff
telethon
```

---

## Configuração de ambiente

As configurações sensíveis ficam fora do código:

`.env`

```
TELEGRAM_API_ID=
TELEGRAM_API_HASH=
TELEGRAM_BOT_TOKEN=
TARGET_GROUP=

GOOGLE_SHEETS_ID=
GOOGLE_SERVICE_ACCOUNT_FILE=
```

Credenciais privadas nunca devem ser versionadas.

---

## Decisões técnicas

### Por que Google Sheets inicialmente?

O projeto não necessita de um banco de dados complexo no começo.

Uma planilha atende:

- histórico de promoções;
- consulta manual;
- validação dos dados;
- acompanhamento do funcionamento.
  Caso o volume aumente, a camada de armazenamento poderá ser substituída sem alterar o restante do sistema.

### Por que usar objetos próprios?

O sistema trabalha com uma entidade central (`Deal`) para evitar que cada módulo tenha sua própria interpretação de promoção.

Isso permite:

```
Mensagem Telegram
        |
        v
      Deal
        |
        +----> Planilha
        |
        +----> Grupo Telegram
        |
        +----> Análises futuras
```

---

## Próximos passos

1. Criar inicialização do projeto (`main.py`);
2. Configurar logger;
3. Criar cliente Telegram;
4. Implementar captura de mensagens;
5. Criar parser inicial;
6. Salvar primeiras promoções na planilha;
7. Criar regras de filtragem.

---

## Visão futura

O DealFlow pode evoluir para:

- classificação automática de promoções;
- análise de histórico de preços;
- pontuação de ofertas;
- integração com múltiplas fontes;
- painel de acompanhamento;
- filtros personalizados por usuário.

---

## Resumo

O DealFlow nasceu para transformar o processo manual de encontrar promoções em um fluxo automatizado, onde apenas ofertas relevantes chegam ao usuário.

O foco inicial é construir uma base simples, gratuita e extensível, priorizando eficiência e organização antes de adicionar complexidade.

```
Não vender como "bot de repost", mas como uma camada de inteligência entre ruído e informação útil.
```
