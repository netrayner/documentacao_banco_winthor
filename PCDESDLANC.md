# 📊 Tabela: PCDESDLANC

> **Descrição (Oracle):** Tabela para gravar os títulos a pagar que foram desdobrados.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Indica o número do lançamento de destino | OPERACIONAL | — |
| DTLANC | DATE | Indica a data do lançamento do título original | OPERACIONAL | — |
| DTDESD | DATE | Indica a data do desdobramento | OPERACIONAL | — |
| CODFUNCDESD | NUMBER(8,0) | Indica o código do usuário do desdobramento | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Indica o código da conta | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Indica o valor do título desdobrado | OPERACIONAL | — |
| VALORDEV | NUMBER(18,6) | Indica o valor de devolução do título desdobrado | OPERACIONAL | — |
| DESCONTOFIN | NUMBER(18,6) | Indica o valor de desconto financeiro do título desdobrado | OPERACIONAL | — |
| TXPERM | NUMBER(18,6) | Indica o valor de juro do título desdobrado | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Indica o número da nota do título desdobrado | OPERACIONAL | — |
| DUPLIC | VARCHAR2(1) | Indica a duplicata da nota do título desdobrado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica a filial do título desdobrado | OPERACIONAL | — |
| INDICE | VARCHAR2(1) | Indica o índice do título desdobrado | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada do título desdobrado | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do parceiro do título desdobrado | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro do título desdobrado | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico do título desdobrado | OPERACIONAL | — |
| RECNUMORIG | NUMBER(8,0) | Indica o número do lançameto original antes do desdobramento. | OPERACIONAL | — |
| RECNUMDESTINO | NUMBER(8,0) | Indica o número do lançamento gerado após o desdobramento. | OPERACIONAL | — |
| DTVENC | DATE | Grava data de vencimento do ultimo titulos desdobrado pela 737. | OPERACIONAL | — |
| DTVENCORIG | DATE | Grava data de vencimento do primeiro titulo desdobrado pela 737. | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(30) | Informaç.ão da rotna que realizou o insert | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Número de Nota de Serviço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
