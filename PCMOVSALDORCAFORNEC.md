# 📊 Tabela: PCMOVSALDORCAFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código movimento saldo RCA/FORNECEDOR. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do usuário. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor. | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário de lançamento. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina de lançamento. | OPERACIONAL | — |
| VALORLANC | NUMBER(18,6) | Valor do lançamento. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do funcionário do cancelamento. | OPERACIONAL | — |
| ROTINACANCEL | VARCHAR2(48) | Código da rotina de cancelamento. | OPERACIONAL | — |
| DTDEVOL | DATE | Data de devolução. | OPERACIONAL | — |
| CODFUNCDEVOL | NUMBER(8,0) | Código do funcionário de devolução. | OPERACIONAL | — |
| ROTINADEVOL | VARCHAR2(48) | Código da rotina de devolução. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequência. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada.. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
