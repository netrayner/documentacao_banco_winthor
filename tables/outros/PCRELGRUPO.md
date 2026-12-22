# 📊 Tabela: PCRELGRUPO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(8,0) | Código do Grupo. | CHAVE PRIMÁRIA (PK) | — |
| CODRELATORIO | NUMBER(4,0) | Código do Relatório. | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem do Grupo. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(80) | Descrição. | OPERACIONAL | — |
| EXIBE_VLCONTABIL | VARCHAR2(1) | Exibir Vl.Contábil. | OPERACIONAL | — |
| EXIBE_VLBASE | VARCHAR2(1) | Exibir Vl.Base. | OPERACIONAL | — |
| EXIBE_VLICMS | VARCHAR2(1) | Exibir Vl.ICMS. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
