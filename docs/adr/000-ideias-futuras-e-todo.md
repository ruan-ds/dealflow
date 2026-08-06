# ADR-000: Ideias futuras e TODO

## Contexto

Este arquivo reúne ideias, backlog e tarefas de documentação que devem orientar decisões e próximos passos do projeto. Segue o padrão de ADRs do repositório: títulos numerados, seções `Contexto`, `Decisão` e `Consequências`.

## Decisão

Manter um ADR-000 vivo com itens curtos e acionáveis. Priorizar esclarecimento arquitetural e tarefas que ajudam a validar o MVP.

### Funcionalidades já implementadas

O projeto tem a base arquitetural inicial planejada, mas ainda não há recursos completamente implementados em produção. A documentação futura deve registrar as entregas à medida que forem concluídas.

### TODO

As próximas melhorias planejadas para o projeto são:

#### Integrar Telegram com Telethon

- Implementar cliente Telegram básico e autenticação (bot/usuário);
- Conectar leitura de mensagens em grupos e canais.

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
