# 📊 Tabela: PCPROVLANCTECHFIN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CLIENTE | NUMBER(6,0) | Codigo do Cliente | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da Nota Fiscal | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da Transacao da Venda | OPERACIONAL | — |
| PRESTAPI | VARCHAR2(2) | Numero da Prestacao | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Numero de identificacao na PCLANC | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor do Lancamento | OPERACIONAL | — |
| TIPO | VARCHAR2(100) | Tipo do Lancamento | OPERACIONAL | — |
| DTLANCAMENTO | TIMESTAMP(6) | Data do Lancamento | OPERACIONAL | — |
| DTPAGTO | TIMESTAMP(6) | Data do Pagamento | OPERACIONAL | — |
| TIPOLANCAMENTO | VARCHAR2(100) | Tipo do Lancamento | OPERACIONAL | — |
| TABELAORIGEM | VARCHAR2(100) | Tabela de Origem | OPERACIONAL | — |
| MOTIVO | VARCHAR2(100) | Motivo do Lancamento | OPERACIONAL | — |
| ERPID | VARCHAR2(100) | ERPID do Lancamento na API | OPERACIONAL | — |
| DTLANC | DATE | Data do lançamento | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| DTEXECUCAOCONCIL | TIMESTAMP(6) | Data e hora da execução da conciliação | OPERACIONAL | — |
| ID | NUMBER(10,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| CONCILIACAOID | NUMBER(10,0) | Identificação da Conciliação\t | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
