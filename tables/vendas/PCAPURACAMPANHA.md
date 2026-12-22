# 📊 Tabela: PCAPURACAMPANHA

> **Descrição (Oracle):** Tabela de apuração de campanha

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| DTINICIO | DATE | Data de início de vigência. | OPERACIONAL | — |
| DTFIM | DATE | Data final de vigência. | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código de RCA. | OPERACIONAL | — |
| TIPOMETA | VARCHAR2(2) | Tipo de meta. | OPERACIONAL | — |
| COLUNA | VARCHAR2(32) | Nome da coluna de critério. | OPERACIONAL | — |
| CODIGO | NUMBER(8,0) | Código do item analisado. | OPERACIONAL | — |
| TIPOPREMIO | VARCHAR2(2) | Tipo de premiação. | OPERACIONAL | — |
| PREVISTO | NUMBER(20,8) | Valor previsto para meta. | OPERACIONAL | — |
| REALIZADO | NUMBER(20,8) | Valor realizado pelo RCA. | OPERACIONAL | — |
| PREMIO | NUMBER(14,2) | Valor do Prêmio. | OPERACIONAL | — |
| VALEGERADO | VARCHAR2(1) | Indica se foi gerado vale. | OPERACIONAL | — |
| NUMDOC | NUMBER(12,0) | Número do documento de vale. | OPERACIONAL | — |
| DATAAPURACAO | DATE | Data de apuração da campanha. | OPERACIONAL | — |
| CODFUNCAPURACAO | NUMBER(8,0) | Código do funcionário que realizou a apuração. | OPERACIONAL | — |
| CODIGO2 | NUMBER(8,0) | Código do item 2 analisado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
