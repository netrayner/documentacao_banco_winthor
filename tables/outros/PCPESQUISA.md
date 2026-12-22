# 📊 Tabela: PCPESQUISA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQUISA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOMEPESQUISA | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| TIPORESPOSTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMMANIF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| SCRIPT | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de inicio da pesquisa. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data de final da pesquisa. | OPERACIONAL | — |
| ATIVA | VARCHAR2(1) | Indica se a pesquisa esta ativa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
