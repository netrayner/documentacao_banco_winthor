# 📊 Tabela: PCLOGRECEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMRECEST | NUMBER(10,0) | Nr. do processamento do recálculo | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto recalculado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial de estoque | OPERACIONAL | — |
| DATA | DATE | Data da realização do recálculo | OPERACIONAL | — |
| QT_ANT | NUMBER(18,6) | Qtde antes do recálculo | OPERACIONAL | — |
| DTINICIOREC | DATE | Data de referência do recálculo | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(100) | Movimentações gerenciais ou contábeis | OPERACIONAL | — |
| QTINICIALREC | NUMBER(18,6) | Qtde no dia inicial do recálculo | OPERACIONAL | — |
| TOT_MOV | NUMBER(18,6) | Total movimentado da data de inicio a data atual. | OPERACIONAL | — |
| QT_FINAL | NUMBER(18,6) | Qtde após recálculo | OPERACIONAL | — |
| OBS | VARCHAR2(2000) | Observações do processamento | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Funcionário que executou o recálculo | OPERACIONAL | — |
| DTFIMPROC | DATE | Data e hora do fim do processamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
