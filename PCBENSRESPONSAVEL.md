# 📊 Tabela: PCBENSRESPONSAVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRESPONSAVEL | NUMBER(8,0) | Indica o código da responsável do bem. | CHAVE PRIMÁRIA (PK) | — |
| DESCRESPONSAVEL | VARCHAR2(60) | Indica a descrição da responsável do bem. | OPERACIONAL | — |
| CODLOCALIZACAO | NUMBER(6,0) | Código da localização do bem. | OPERACIONAL | — |
| PERMITEALTERALOCAL | VARCHAR2(1) | Permite alterar localização do bem no lançamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
