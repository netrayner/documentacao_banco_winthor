# 📊 Tabela: PCLANCINTERMEDIARIACC

> **Descrição (Oracle):** Tabela de lançamentos intermediários de centro de custo - integração

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSCENTROCUSTO | NUMBER(12,0) | Núm. Trans. Centro custo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. Filial | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor de rateio do lançamento | OPERACIONAL | — |
| NUMTRANSLANCTO | NUMBER(38,0) | Número do lançamento contabil da PCLANCINTERMEDIARIA | OPERACIONAL | — |
| AGRUPALANCAMENTO | VARCHAR2(2000) | Agrupamento utilizado totalizador da 2130 | OPERACIONAL | — |
| PERCRATEIO | NUMBER(9,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
