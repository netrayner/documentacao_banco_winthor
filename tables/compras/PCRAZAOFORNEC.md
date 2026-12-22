# 📊 Tabela: PCRAZAOFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(12,0) | Indica o número de sequência. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor. | OPERACIONAL | — |
| DATA | DATE | Indica a data do lançamento. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(60) | Indica o historico do lançamento. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Indica o número de nota | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(12,0) | Indica o número da transação. | OPERACIONAL | — |
| DUPLI | VARCHAR2(2) | Indica o número da duplicata/percela. | OPERACIONAL | — |
| VALOR | NUMBER(18,2) | Indica o valor do lançamento. | OPERACIONAL | — |
| VLDEBITO | NUMBER(18,2) | Indica o valor do débito. | OPERACIONAL | — |
| VLCREDITO | NUMBER(18,2) | Indica o valor do crédito. | OPERACIONAL | — |
| TIPO | VARCHAR2(3) | Indica o tipo de lançamento. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Numero de lançamento do título | OPERACIONAL | — |
| FORMAAPURACAO | VARCHAR2(1) | Forma de apuração dos lançamentos (P - Pagamento / C - Compensação) | OPERACIONAL | — |
| DATAGERACAO | DATE | Data em que os lançamentos foram gerados na tabela | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
