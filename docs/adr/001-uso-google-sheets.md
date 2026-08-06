# ADR-001: Uso inicial do Google Sheets como armazenamento

## Contexto

Para o MVP precisamos de uma forma simples e acessível de persistir registros de promoções (historico, verificação e inspeção manual). Considerando custo, simplicidade e facilidade de acesso, uma planilha atende bem às necessidades iniciais.

## Decisão

Usar Google Sheets (via API e `gspread`) como solução de armazenamento inicial.

Motivos:

- Baixo custo operacional e não requer infra adicional;
- Fácil de consultar manualmente e validar dados;
- Bom para prototipagem rápida e para exposições internas;
- Permite trocar a camada de storage posteriormente por um banco sem alterar a maioria dos módulos.

Referências de implementação: [src/dealflow/storage/sheets.py](src/dealflow/storage/sheets.py)

## Consequências

- Vantagens:
  - Rápida iteração e visibilidade;
  - Controle simples de acesso via contas de serviço.
- Desvantagens/limitações:
  - Não é otimizado para alto volume de escrita/consulta;
  - Conciliação de concorrência mais complexa;
  - Limitações de quota da API podem exigir migração.

- Mitigação: projetar a camada `repository` para isolar a implementação (veja [src/dealflow/storage/repository.py](src/dealflow/storage/repository.py)).
