# 📊 Tabela: PCSALDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Indica o código do plano de contas. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Indica o mês do lançamento. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Indica o ano do lançamento. | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Indica o código reduzido. | CHAVE PRIMÁRIA (PK) | — |
| VALORDEBITO | NUMBER(22,2) | Indica o valor do débito. | OPERACIONAL | — |
| VALORCREDITO | NUMBER(22,2) | Indica o valor do crédito. | OPERACIONAL | — |
| VLRDEBENCERRAMENTO | NUMBER(22,2) | Indica o valor débito encerramento. | OPERACIONAL | — |
| VLRCREENCERRAMENTO | NUMBER(22,2) | Indica o valor crédito encerramento. | OPERACIONAL | — |
| VLRDEBCONCIL | NUMBER(22,2) | Indica o valor de débito conciliado | OPERACIONAL | — |
| VLRCRECONCIL | NUMBER(22,2) | Indica o valor de crédito conciliado | OPERACIONAL | — |
| VLRDEBCONCILENCERRAMENTO | NUMBER(22,2) | Indica o valor de débito conciliado levando em conta o encerramento | OPERACIONAL | — |
| VLRCRECONCILENCERRAMENTO | NUMBER(22,2) | Indica o valor de crédito conciliado levando em conta o encerramento | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do Exercício | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
