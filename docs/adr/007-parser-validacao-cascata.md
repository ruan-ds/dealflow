# ADR-007: Implementação inicial do parser de mensagens

## Contexto

A fase de implementação do Parser exigiu transformar o histórico de mensagens coletadas em regras de extração práticas. Com o listener em funcionamento e o dataset versionável em `tests/fixtures/messages.txt`, foi possível entender melhor os formatos reais de publicações em diferentes grupos.

A análise mostrou que não existia um único padrão de postagem: cada grupo tinha seu próprio "dialeto", com variações de blocos de preço, cupom, links, emojis, listas de produtos, avisos de esgotado, conteúdos institucionais e outros ruídos.

## Decisão

Implementar o parser inicial em `src/dealflow/scraper/parser.py`, com foco em normalização, identificação do nome, extração de preço e captura de link.

Os principais pontos da decisão foram:

- usar normalização de texto para interpretar mensagens sem alterar a versão original;
- implementar extração de nome a partir da linha onde uma keyword configurada é encontrada;
- tratar preço de forma resiliente a variações de símbolos e separadores;
- capturar links preservando o formato original;
- manter `descricao` no `Deal` com a mensagem original para auditoria;
- carregar palavras-chave por configuração externa (via `config.py` e `KEYWORDS_PATH`).

Referências de implementação:

- [src/dealflow/scraper/parser.py](src/dealflow/scraper/parser.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)
- [tests/integration/test_parser.py](tests/integration/test_parser.py)

## Consequências

- Vantagens:
  - definiu uma base inicial de extração de promoções;
  - preservou a mensagem original para auditoria;
  - facilitou a futura separação entre interpretação e validação;
  - permitiu evoluir o parser com dados reais.

- Limitações:
  - o parser inicial não cobre todas as variações existentes;
  - novas famílias de mensagens ainda precisam ser testadas e adaptadas.

- Impacto arquitetural:
  - o parser passou a ser o componente responsável apenas pela interpretação dos campos;
  - a extração de cupons e as regras de aprovação poderiam ser tratadas em componentes separados.
