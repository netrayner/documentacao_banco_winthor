# 📊 Tabela: PCESTROLO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMROLO | VARCHAR2(10) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o número do lote. | OPERACIONAL | — |
| DTVENC | DATE | Indica a data de vencimento do lote. | OPERACIONAL | — |
| CODCOR | NUMBER(10,0) | Código da Cor | OPERACIONAL | — |
| QTESTMIN | NUMBER(22,8) | Qtde minima de estoque | OPERACIONAL | — |
| OBSLOTE | VARCHAR2(40) | Observação do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
