# ADR-008: Arquitetura de validação em cascata e IA para cupons

## Contexto

A etapa seguinte do parser revelou que os grupos de Telegram apresentavam muitos dialetos e ruídos, tornando um parser baseado em templates muito vulnerável.

Em vez de tentar compreender todas as mensagens, o sistema passou a priorizar uma sequência de filtragem: primeiro identificar mensagens candidatas, depois extrair campos essenciais, e por último considerar o enriquecimento semântico de cupons.

## Decisão

Adotar uma arquitetura de validação em cascata para aprovação de mensagens e usar IA como solução futura para extração de cupons.

Os principais pontos da decisão foram:

- implementar uma sequência de aprovação em `src/dealflow/filters/rules.py`:
  - verificar se a mensagem contém palavra-chave relevante configurada pelo usuário;
  - verificar se a mensagem possui um preço reconhecível;
  - verificar se a mensagem possui um link válido;
- usar o parser em `src/dealflow/scraper/parser.py` apenas após a mensagem ser considerada candidata;
- preservar a mensagem original no objeto `Deal` e extrair links a partir do texto original, não do texto normalizado;
- reconhecer que cupons têm alta variabilidade de formato e que um parser tradicional seria frágil para todos os casos;
- delegar a extração de cupons a uma camada de IA, atualmente implementada em `src/dealflow/ai/gemini.py` usando Google Gemini;
- construir a extração de cupons a partir de linhas que contêm palavras como "cupom" ou "cupons", reduzindo o escopo do modelo e evitando análise de texto completo.

Implementação de IA:

- `src/dealflow/scraper/ai_coupon_parser.py` identifica a linha de cupom mais provável;
- `dealflow.ai.gemini.extract_coupons` envia essa linha ao modelo Gemini com instruções explícitas para retornar apenas códigos exatos;
- o resultado populates `Deal.cupom` como uma lista de códigos unidos por vírgula;
- as variáveis de ambiente necessárias são `GOOGLE_GEMINI_API_KEY` e `GOOGLE_GEMINI_MODEL`.

Referências de implementação:

- [src/dealflow/filters/rules.py](src/dealflow/filters/rules.py)
- [src/dealflow/scraper/parser.py](src/dealflow/scraper/parser.py)
- [src/dealflow/scraper/ai_coupon_parser.py](src/dealflow/scraper/ai_coupon_parser.py)
- [src/dealflow/ai/gemini.py](src/dealflow/ai/gemini.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)
- [tests/integration/test_parser.py](tests/integration/test_parser.py)

## Consequências

- Vantagens:
  - reduz a superfície de erros do parser;
  - descarta mensagens não relevantes antes de investir em extração;
  - mantém o parser rápido e determinístico para campos essenciais;
  - prepara o sistema para um componente especializado em cupons.

- Limitações:
  - a extração de cupons depende de uma futura etapa de IA;
  - o fluxo ainda depende de keywords configuradas adequadamente.

- Impacto arquitetural:
  - separação clara entre validação e interpretação;
  - definição de cupons como caso de uso de IA especializada;
  - fluxo mais robusto e menos sujeito a variações de templates.
