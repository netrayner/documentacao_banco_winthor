# 📊 Tabela: PCECOMMERCEUNILEVERFILA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| TABELA | VARCHAR2(50) | Nome da tabela a ser replicada | CHAVE PRIMÁRIA (PK) | — |
| ID | VARCHAR2(50) | RowID do registro da tabela a ser replicado | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data de inclusão do registro na fila | CHAVE PRIMÁRIA (PK) | — |
| OBSERVACAO | VARCHAR2(100) | Observação do registro a ser enviado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
