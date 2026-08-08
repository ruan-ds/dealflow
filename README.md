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
- Parser inicial com validação em cascata por keyword, preço e link
- Extração de dados estruturados (preço, cupom, links)
- Preparação de cupons como etapa futura de IA especializada
- Dataset versionável de mensagens para refinar o parser e testes
- Filtros configuráveis por palavra-chave e delegação de regras
- Persistência em Google Sheets para validação manual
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

- `bot`: comunicação com o Telegram;
- `scraper`: extração de dados das mensagens;
- `filters`: validação de promoções;
- `storage`: persistência dos registros;
- `annotation`: definição da entidade `Deal`.

O parser trabalha com normalização e extração de campos essenciais, enquanto a validação em cascata descarta ruído antes de criar um `Deal`.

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
2. Inicie o coletor de mensagens;
3. Aguarde a captura de promoções;
4. As ofertas aprovadas são gravadas na planilha e podem ser analisadas.

## Exemplo de saída

O sistema gera registros como:

```json
{
  "nome": "Produto Exemplo",
  "valor": 99.9,
  "cupom": "PROMO10",
  "data": "2026-08-06T12:00:00",
  "link_item": "https://example.com/produto",
  "link_cupom": "https://example.com/cupom",
  "descricao": "Oferta especial com frete grátis",
  "origem": "Grupo Telegram",
  "id": "abc123",
  "enviado": false
}
```

## Status do projeto

Este projeto está em fase inicial, com foco em simplicidade e extensibilidade. Novas funcionalidades podem ser adicionadas conforme necessário.

## Licença

Este projeto é livre para uso, adaptação e experimentação. Se desejar, você pode expandir e publicar versões derivadas com suas próprias melhorias.
