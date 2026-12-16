# 📊 Tabela: PCLOGDESCVENDOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DUPLIC | NUMBER(10,0) | Numero da nota do título | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestacao do titulo | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor do titulo | OPERACIONAL | — |
| CONTRATOVENDOR | NUMBER(10,0) | Numero do contrato de desconto/vendor | OPERACIONAL | — |
| DTFECHAVENDOR | DATE | Data de fechamento do documento | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(300) | Observacao adicionais | OPERACIONAL | — |
| VLTXVENDOR | NUMBER(14,6) | Valor da taxa de vendor | OPERACIONAL | — |
| VLCONTRATOVENDOR | NUMBER(10,2) | Valor do contrato de vendor | OPERACIONAL | — |
| VLCUSTODOCVENDOR | NUMBER(10,2) | Valor de custo do documento | OPERACIONAL | — |
| CODBANCOVENDOR | NUMBER(4,0) | Codigo do banco de vendor | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do documento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Codigo do funcionario que cancelou o documento | OPERACIONAL | — |
| NUMTRANSVENDOR | NUMBER(8,0) | Numero de transacao do documento | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transacao de venda do titulo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial do titulo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
