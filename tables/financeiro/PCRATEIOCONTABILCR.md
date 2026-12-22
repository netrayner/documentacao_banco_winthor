# 📊 Tabela: PCRATEIOCONTABILCR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSLANCTO | NUMBER(38,0) | Número do transação que gerou o lançamento | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTRORECEITA | VARCHAR2(40) | Código do centro de receita | CHAVE PRIMÁRIA (PK) | — |
| NATUREZA | VARCHAR2(1) | Natureza da operação | OPERACIONAL | — |
| VALOR | NUMBER(22,2) | Valor do lançamento | OPERACIONAL | — |
| PERCRATEIO | NUMBER(10,6) | Percentual de rateio | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABILCR | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
