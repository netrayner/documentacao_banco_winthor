# 📊 Tabela: PCLIMCRED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Indica o código do lançamento. | CHAVE PRIMÁRIA (PK) | — |
| CODDCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(30) | Indica a descrição da sazonalidade. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de inicio. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data final. | OPERACIONAL | — |
| PERCAUMENTO | NUMBER(7,3) | Indica o percentual de aumento. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Indica o código do RCA. | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor para calcular o percentual de aumento referente a sazonalidade de crédito. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
