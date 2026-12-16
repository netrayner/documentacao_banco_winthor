# 📊 Tabela: PCDEPRECIACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código filial. | CHAVE PRIMÁRIA (PK) | — |
| SEQDEPRECIACAO | NUMBER(10,0) | Indica a sequencial da depreciação. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Indica o mês depreciado. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Indica o ano depreciado. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(10,0) | Indica o número da transação. | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Indica o tipo da transação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do bem. | OPERACIONAL | — |
| DATAULTDEPRECIACAO | DATE | Indica a data da ultima depreciação. | OPERACIONAL | — |
| VLRDEPRECACUMULADA | NUMBER(18,2) | Indica o valor da depreciação acumulado. | OPERACIONAL | — |
| VALORBEM | NUMBER(18,2) | Indica o valor do bem. | OPERACIONAL | — |
| VLRDEPRECMES | NUMBER(18,2) | Indica o valor depreciado do mês. | OPERACIONAL | — |
| BEMSALVO | VARCHAR2(1) | Indica se o calculo foi salvo. | OPERACIONAL | — |
| NUMLANCTOCONTABIL | NUMBER(38,0) | Indica número do lançamento. | OPERACIONAL | — |
| QTDDIASDEPRECIADOS | NUMBER(6,0) | Quantidade de dias depreciados. | OPERACIONAL | — |
| SEQBENSPATRIMONIAIS | NUMBER(10,0) | Sequência do bem individualizado. | OPERACIONAL | — |
| VALORCORRIGIDOBEM | NUMBER(18,2) | Indica o Valor corrigido do bem | OPERACIONAL | — |
| VLRDEPRECACUMULADACORRIGIDO | NUMBER(18,2) | Indica o valor da depreciação acumulado do valor corrigido. | OPERACIONAL | — |
| VLRDEPRECMESCORRIGIDO | NUMBER(18,2) | Indica o valor depreciado do mês sobre o valor corrigido do bem. | OPERACIONAL | — |
| NUMLANCTOCONTABILCORRIGIDO | NUMBER(38,0) | Núm. Lançamento contábil por Valor Corrigido | OPERACIONAL | — |
| NUMLANCTOCONTABILATRIBUIDO | NUMBER(38,0) | Núm. Lançamento contábil por Valor Atribuído | OPERACIONAL | — |
| VALORATRIBUIDOBEM | NUMBER(18,2) | Indica o Valor Atribuído do bem | OPERACIONAL | — |
| VLRDEPRECACUMULADAATRIBUIDO | NUMBER(18,2) | Indica o valor da depreciação acumulado do valor atribuído. | OPERACIONAL | — |
| VLRDEPRECMESATRIBUIDO | NUMBER(18,2) | Indica o valor depreciado do mês sobre o valor atribuído do bem. | OPERACIONAL | — |
| TIPOCALCDEPRECIACAO | VARCHAR2(2) | Tipo do cáculo de depreciação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
