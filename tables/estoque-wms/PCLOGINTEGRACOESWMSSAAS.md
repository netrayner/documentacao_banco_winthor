# 📊 Tabela: PCLOGINTEGRACOESWMSSAAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do log | OPERACIONAL | — |
| PATCH | VARCHAR2(100) | Patch do endpoint | OPERACIONAL | — |
| BODY | CLOB | Corpo da request ou da response | OPERACIONAL | — |
| TIPO | VARCHAR2(50) | Tipo de operação | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(500) | Descrição do log | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(100) | Identificador do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
