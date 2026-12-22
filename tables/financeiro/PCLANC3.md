# 📊 Tabela: PCLANC3

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PREST | VARCHAR2(3) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTPEDIDO | DATE | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTVENC | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| INDICE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRAZO | NUMBER(6,0) | . | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Indica o número da rotina que alterou o registro. | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor da despesa financeira da parcela. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número do título de contas a pagar | OPERACIONAL | — |
| FORMAPGTO | VARCHAR2(2) | Forma de pagamento do controle de embarque | OPERACIONAL | — |
| TIPO | NUMBER(3,0) | Define o tipo de Contas a Pagar previsto | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta | OPERACIONAL | — |
| CONTA | VARCHAR2(40) | Conta | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Data da competência | OPERACIONAL | — |
| RATEIOCENTROCUSTOMANUAL | VARCHAR2(1) | Rateio manual de centro de custo | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da Sefaz | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
