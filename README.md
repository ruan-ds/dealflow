# DealFlow

Projeto open-source em Python para capturar, filtrar e distribuir promoções encontradas em grupos e canais do Telegram.

## Visão geral

A aplicação permite:

- monitorar grupos e canais do Telegram;
- identificar mensagens de promoções;
- extrair informações relevantes de texto livre;
- aplicar filtros para reduzir ruído;
- armazenar promoções aprovadas;
- encaminhar ofertas relevantes para um destino controlado.

A arquitetura foi organizada em módulos independentes para facilitar manutenção e evolução futura.

## Funcionalidades

- Captura de mensagens de promoções no Telegram
- Pipeline inicial executável com ingestão, validação, parsing, deduplicação, persistência e envio
- Bot real em funcionamento com Telegram e Google Sheets integrados
- Extração de dados estruturados (nome, preço, cupom, links, data, origem)
- Persistência em Google Sheets como fonte de verdade
- Filtros configuráveis por palavra-chave e validação determinística
- Fallback de envio estruturado quando o encaminhamento nativo do Telegram falha
- Notificação privada opcional pela Bot API do Telegram
- Estrutura modular para expansão futura

## Estrutura do projeto

- src/dealflow/main.py: ponto de entrada da aplicação
- src/dealflow/annotation/: modelos de dados e anotações
- src/dealflow/config/: configuração e variáveis de ambiente
- src/dealflow/bot/: integração com Telegram
- src/dealflow/scraper/: parser e extração de conteúdo
- src/dealflow/filters/: regras de filtragem e validação
- src/dealflow/storage/: persistência e abstração de storage
- docs/adr/: registros de decisões de arquitetura

## Arquitetura do fluxo

O sistema separa responsabilidades em camadas:

- `bot`: comunicação com o Telegram e envio das promoções;
- `scraper`: extração de dados das mensagens;
- `filters`: validação de promoções;
- `storage`: persistência dos registros;
- `annotation`: definição da entidade `Deal`.

O `main.py` é a composição raiz do pipeline, conectando as abstrações existentes sem criar camadas intermediárias adicionais.
O parser trabalha com normalização e extração de campos essenciais, enquanto a validação em cascata descarta ruído antes de criar um `Deal`.

## Onde o DealFlow roda

Na minha instalação, o DealFlow roda como serviço do systemd em um HP Mini de 2010 com Debian e 2 GB de RAM. Administro o servidor via SSH e posso encerrar a sessão sem interromper o processamento das ofertas.

Documentei a escolha do equipamento e o diagnóstico de uma falha de conexão SSH no [repositório do homelab](https://github.com/ruan-ds/homelab).

## Requisitos

- Python 3.11+
- uv

## Como executar

1. Instale o uv, se ainda não estiver disponível:

```bash
pip install uv
```

2. Crie e sincronize o ambiente do projeto:

```bash
uv sync
```

3. Execute a aplicação:

```bash
uv run dealflow
```

## Fluxo de uso

1. Configure as credenciais do Telegram e do Google Sheets;
2. Inicie o coletor de mensagens com `uv run dealflow`;
3. Aguarde a captura de promoções candidatas;
4. As ofertas aprovadas são gravadas na planilha e encaminhadas ao grupo de destino;
5. Se a notificação privada estiver configurada, o usuário também recebe um resumo da promoção.

### Notificação privada

A notificação usa a Bot API do Telegram e é opcional. Configure `TELEGRAM_BOT_TOKEN` com o token do bot criado pelo BotFather e `NOTIFICATION_CHAT` com o ID pessoal do destinatário. O usuário precisa iniciar uma conversa privada com o bot usando `/start` antes da primeira notificação.

O encaminhamento para `TARGET_GROUP` continua sendo realizado pelo Telethon. O `Sender` tenta encaminhar a mensagem original e envia uma mensagem formatada quando o encaminhamento falha. Falhas da Bot API são registradas sem interromper o fluxo principal; sem `NOTIFICATION_CHAT`, a notificação privada fica desabilitada.

## Exemplo de saída

O sistema gera registros como:

```json
{
  "nome": "Produto Exemplo",
  "preco": "1277,50",
  "cupom": "PROMO10",
  "data": "2026-08-06T12:00",
  "link_item": "https://example.com/produto",
  "link_cupom": "https://example.com/cupom",
  "descricao": "Oferta especial com frete grátis",
  "origem": "Grupo Telegram"
}
```

## Status do projeto

O pipeline inicial está operacional e validado no ambiente real. O bot já foi lançado no modo de execução contínua, com Telegram recebendo mensagens, Google Sheets como fonte de verdade e envio ao grupo de destino.

A execução real já passou pelo teste de ingestão completa: mensagens candidatas são validadas, transformadas em `Deal`, verificadas contra duplicidade, salvadas no Google Sheets e encaminhadas ao grupo de destino.

O sistema permanece em fase inicial, mas com a primeira camada de persistência e distribuição concluída. Novas funcionalidades podem ser adicionadas conforme necessário.

## Licença

Este projeto é livre para uso, adaptação e experimentação. Se desejar, você pode expandir e publicar versões derivadas com suas próprias melhorias.
