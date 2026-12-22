# 📊 Tabela: PCLOTECONT

> **Descrição (Oracle):** Tabela para controle de lotes contábeis.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| CODLOTE | NUMBER(38,0) | Indica o código do lote que foi informado no lançamento contábil. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Indica o mês do lançamento contábil. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Indica o ano do lançamento contábil. | CHAVE PRIMÁRIA (PK) | — |
| VALORLOTE | NUMBER(22,2) | Indica o valor do Lote no lançamento contábil. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
