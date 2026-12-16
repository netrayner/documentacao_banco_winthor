# 📊 Tabela: PCMOVCRCAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(8,0) | Armazena código do banco o qual caixa foi acertado. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Indica o código conta receita ou despesa. | OPERACIONAL | — |
| NUMDOC | NUMBER(10,0) | Indica o número do documento. | OPERACIONAL | — |
| SEQDOC | VARCHAR2(8) | Indica o sequência do documento. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Indica o código cobrança. | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(2) | Indica o tipo do parceiro. | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(6,0) | Indica o código do parceiro. | OPERACIONAL | — |
| DTVENC | DATE | Indica o data de vencimento. | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Indica o valor documento. | OPERACIONAL | — |
| VPAGO | NUMBER(18,6) | Indica o valor pago. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(20) | Indica o tipo de operação. | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Indica o código funcionário responsável pelo caixa. | OPERACIONAL | — |
| TXPERM | NUMBER(18,6) | Indica o valor dos juros. | OPERACIONAL | — |
| VALORDESC | NUMBER(18,6) | Indica o valor do desconto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
