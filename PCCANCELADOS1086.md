# 📊 Tabela: PCCANCELADOS1086

> **Descrição (Oracle):** Tabela de Formulários Cancelados, necessários para exportação na rotina 1086.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCANC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATACANC | DATE | Sem descrição | OPERACIONAL | — |
| DISPOSITIVO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| MODELO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMFORMULARIO1 | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| NUMFORMULARIO2 | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| AIDF | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial do documento cancelado (rotina 1086). | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
