# 📊 Tabela: PCRATEIOCONTABILCC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código filial do rateio | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSLANCTO | NUMBER(38,0) | Núm. Trans. Lancto contábil | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | CHAVE PRIMÁRIA (PK) | — |
| NATUREZA | VARCHAR2(1) | Natureza do lançamento contábil | OPERACIONAL | — |
| VALOR | NUMBER(22,2) | Valor do rateio | OPERACIONAL | — |
| PERCRATEIO | NUMBER(10,6) | Percentual do rateio | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
