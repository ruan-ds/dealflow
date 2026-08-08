# ADR-007: Implementação inicial do parser de mensagens

## Contexto

A fase de desenvolvimento do parser foi o momento em que o projeto saiu da tentativa de interpretar todas as mensagens como um texto único e passou a construir uma estratégia baseada em dados reais.

O listener continuou coletando mensagens, e uma rotina de histórico foi criada para armazenar cerca de 100 mensagens por grupo em `tests/fixtures/messages.txt`. Esse dataset permitiu análise de padrões sem depender exclusivamente da operação ao vivo.

A análise revelou um conjunto variado de dialetos de grupos com estruturas diferentes, incluindo blocos de preço, títulos, cupons, links, emojis, listas de produtos, avisos de esgotado, mensagens institucionais e outros ruídos.

## Decisão

Implementar o parser inicial em `src/dealflow/scraper/parser.py` como componente responsável pela interpretação dos campos essenciais a partir de texto normalizado, preservando a mensagem original para auditoria.

Os principais pontos da decisão foram:

- usar o dataset versionável para guiar a construção do parser e validar os padrões identificados;
- normalizar texto apenas para facilitar a extração, sem alterar a mensagem original armazenada em `Deal.descricao`;
- identificar o nome do produto pela linha onde uma keyword relevante aparece;
- extrair preço e link de forma robusta, mas sem tentar compreender todos os formatos possíveis de mensagem;
- carregar palavras-chave de forma externa via `config.py` e `KEYWORDS_PATH`, permitindo expansão sem código novo;
- preservar a mensagem original completa para auditoria e rastreabilidade.

Referências de implementação:

- [src/dealflow/scraper/parser.py](src/dealflow/scraper/parser.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)
- [tests/integration/test_parser.py](tests/integration/test_parser.py)

## Consequências

- Vantagens:
  - definiu uma base estável de interpretação de mensagens;
  - permitiu evoluir o parser a partir de dados reais e versionáveis;
  - preservou o original para futuros diagnósticos;
  - deixou o parser mais previsível e menos dependente de formatos específicos.

- Limitações:
  - o parser inicial não cobre todos os dialetos e ainda precisa evoluir;
  - mensagens novas ou muito atípicas continuarão exigindo ajustes.

- Impacto arquitetural:
  - o parser passou a ser um componente de interpretação clara;
  - a extração de cupons, preços e links ficou separada das regras de aprovação;
  - o sistema ficou preparado para validação incremental e para futuras camadas de enriquecimento.
