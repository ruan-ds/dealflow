# ADR-003: Persistência com Google Sheets e OAuth 2.0

## Contexto

O projeto precisava de uma camada de persistência funcional para o MVP, com suporte a escrita e leitura simples de registros de promoções. O armazenamento inicial foi definido em Google Sheets, mas a autenticação via Service Account mostrou-se inadequada para o contexto do projeto por restrições de segurança impostas pelo Google Cloud.

Para manter a solução viável e segura, foi necessário substituir essa autenticação por um fluxo baseado em OAuth 2.0, com autenticação de usuário e reutilização automática do arquivo `token.json`.

A camada de configuração também precisou ser centralizada para garantir consistência entre carregamento de variáveis de ambiente, paths de credenciais, identificação da planilha e timezone de São Paulo.

## Decisão

Implementar a persistência do MVP usando Google Sheets com autenticação OAuth 2.0, em vez de Service Account.

Os principais pontos da decisão foram:

- usar Google Sheets como armazenamento inicial do MVP;
- substituir autenticação por Service Account por OAuth 2.0 para atender restrições de segurança do Google Cloud;
- implementar um fluxo de autenticação de usuário com geração e reutilização automática do `token.json`;
- centralizar configuração em `config`, incluindo variáveis de ambiente, credenciais, ID da planilha e timezone de São Paulo;
- separar a camada de storage em módulos específicos para autenticação (`auth.py`) e acesso à planilha (`sheets.py`);
- validar a integração com um teste de escrita bem-sucedido no Google Sheets.

Referências de implementação:

- [src/dealflow/storage/auth.py](src/dealflow/storage/auth.py)
- [src/dealflow/storage/sheets.py](src/dealflow/storage/sheets.py)
- [src/dealflow/storage/repository.py](src/dealflow/storage/repository.py)
- [src/dealflow/config/config.py](src/dealflow/config/config.py)

## Consequências

- Vantagens:
  - a camada de persistência passou a ser funcional para o MVP;
  - a solução ficou mais alinhada com as políticas de segurança do Google Cloud;
  - a autenticação do usuário passou a ser reutilizável e mais simples de operar localmente;
  - a separação entre autenticação, acesso à planilha e repositório deixou o design mais limpo e desacoplado.

- Limitações:
  - a solução ainda depende de um fluxo humano de autorização inicial;
  - o Google Sheets continua sendo uma solução de armazenamento simples, adequada apenas para o MVP;
  - o projeto precisará evoluir para um repositório mais robusto se o volume e a complexidade crescerem.

- Impacto arquitetural:
  - a lógica de negócio ficou isolada da camada de persistência;
  - o projeto passou a ter uma base de armazenamento funcional para suportar o futuro repositório e a integração com o Telegram.
