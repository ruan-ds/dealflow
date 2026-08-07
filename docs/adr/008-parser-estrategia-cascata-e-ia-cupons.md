# ADR-008: Arquitetura de validação em cascata e IA para cupons

## Contexto

A primeira proposta do parser considerou famílias de templates e reconhecedores específicos para cada tipo de mensagem. No entanto, a análise do dataset versionável revelou que os grupos do Telegram tinham muitos dialetos distintos, e que tentar estruturar um único parser para todos os casos resultaria em um sistema frágil e difícil de manter.

A fase seguinte, portanto, foi repensar o problema como um pipeline de redução de incerteza: antes de tentar interpretar completamente uma mensagem, verificar se ela tinha características suficientes para ser uma oferta válida.

## Decisão

Adotar uma validação em cascata no filtro de mensagens e reservar a extração de cupons complexos para uma camada futura de IA.

Os principais pontos da decisão foram:

- implementar uma cascata de regras progressivas em `src/dealflow/filters/rules.py`:
  - verificar se a mensagem contém palavra-chave relevante configurada pelo usuário;
  - verificar se a mensagem possui um preço reconhecível;
  - verificar se a mensagem possui um link válido;
- usar o parser apenas após a validação básica para extrair campos essenciais;
- separar claramente interpretação (parser) e aprovação de candidatos (rules);
- preservar a mensagem original no objeto `Deal` e extrair links a partir do texto original;
- não expandir o parser tradicional para capturar todos os formatos de cupons, pois cupons apresentam alta variabilidade de forma e contexto;
- planejar a extração de cupons como uma etapa de enriquecimento usando IA especializada (por exemplo, agente Gemini gratuito) para analisar regiões prováveis da mensagem onde cupons aparecem.

Referências de implementação:

- [src/dealflow/filters/rules.py](src/dealflow/filters/rules.py)
- [src/dealflow/scraper/parser.py](src/dealflow/scraper/parser.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)
- [tests/integration/test_parser.py](tests/integration/test_parser.py)

## Consequências

- Vantagens:
  - simplifica o fluxo de extração;
  - descarta ruídos antes da tentativa de interpretação completa;
  - mantém o parser rápido e determinístico para campos essenciais;
  - prepara a base para um agente de IA de cupons sem complicar a lógica principal.

- Limitações:
  - a extração de cupons depende de uma futura etapa de IA;
  - o sistema continua dependente da qualidade das palavras-chave configuradas pelo usuário.

- Impacto arquitetural:
  - o projeto ganhou uma separação nítida entre validação de candidaturas e interpretação de dados;
  - a extração de cupons foi qualificada como um caso de uso de IA especializada;
  - o pipeline ficou mais escalável e menos suscetível a erros decorrentes de templates variados.
