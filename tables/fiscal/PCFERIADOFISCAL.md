# 📊 Tabela: PCFERIADOFISCAL

> **Descrição (Oracle):** Feriados Fiscais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFERIADO | NUMBER(6,0) | Codigo do feriado | CHAVE PRIMÁRIA (PK) | — |
| DESCFERIADO | VARCHAR2(40) | Descricao do feriado | OPERACIONAL | — |
| DIA | NUMBER(2,0) | dia | OPERACIONAL | — |
| MES | NUMBER(2,0) | mês | OPERACIONAL | — |
| ANO | NUMBER(4,0) | ano | OPERACIONAL | — |
| CONSIDTODOSANOS | VARCHAR2(1) | considera todos os anos | OPERACIONAL | — |
| TIPOFERIADO | VARCHAR2(1) | tipo feriado | OPERACIONAL | — |
| UFFERIADO | VARCHAR2(2) | uf feriado | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | cidade feriado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
