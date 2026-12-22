# 📊 Tabela: PCDESDLANCOPERACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Numero do lançamento que originou desdobramento | CHAVE PRIMÁRIA (PK) | — |
| CODROTINADESD | VARCHAR2(100) | Codigo da rotina que fez o desdobramento | OPERACIONAL | — |
| OPERACAODESD | VARCHAR2(50) | Tipo da operação de desdobramento: NORMAL / ESTORNO / ESTORNOIGNORADO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
