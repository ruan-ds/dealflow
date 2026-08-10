# ADR-009: Google Sheets como fonte de verdade de duplicidade

## Contexto

A partir deste momento, o Google Sheets será considerado a fonte de verdade para determinar se uma promoção já foi processada. O sistema deverá usar o campo `link_item` como identificador único para verificação de duplicidade entre promoções.

O fluxo do sistema passará a ser composto pelas seguintes etapas:

- leitura da mensagem do Telegram;
- aplicação dos filtros de validação;
- parsing para extrair a promoção e construir o `Deal`;
- consulta ao Google Sheets para verificar se o `link_item` já existe;
- persistência do `Deal` na planilha apenas se o link ainda não estiver registrado;
- encaminhamento da mensagem aprovada para o grupo de destino no Telegram.

O Telegram é apenas um canal temporário de distribuição: suas mensagens expiram após sete dias e não devem ser usadas como fonte de histórico ou controle de estado.

## Decisão

- Definir o Google Sheets como fonte de verdade para promoções processadas.
- Usar `link_item` como chave de duplicidade ao verificar se uma promoção já foi registrada.
- Remover o campo `enviado` do modelo `Deal` por não ter mais utilidade no fluxo de dados.
- Tratar o Telegram como um meio de distribuição temporário, não como repositório de estado.
- Garantir que a persistência no Google Sheets seja o registro definitivo das promoções aprovadas.

## Consequências

- Vantagens:
  - evita duplicação de promoções usando um único identificador persistente;
  - simplifica o modelo de domínio, eliminando o controle de estado no `Deal` via campo `enviado`;
  - reduz o risco de decisões baseadas em dados efêmeros do Telegram;
  - centraliza o histórico de promoções no Google Sheets.

- Limitações:
  - a confiabilidade do fluxo passa a depender da disponibilidade do Google Sheets;
  - o `link_item` deve ser extraído de forma consistente para funcionar como chave de duplicidade;
  - qualquer mudança no formato das mensagens ou nos links pode exigir ajustes no parser e na verificação de duplicatas.

- Impacto arquitetural:
  - a camada de storage assume o papel de fonte de verdade;
  - o Telegram permanece na camada de ingestão e distribuição, não na camada de estado;
  - o sistema passa a depender de uma verificação ativa no registro persistido antes de salvar e distribuir uma promoção.
