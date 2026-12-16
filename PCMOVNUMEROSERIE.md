# 📊 Tabela: PCMOVNUMEROSERIE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(60) | Número de série | OPERACIONAL | — |
| NUMTRANSNUMEROSERIE | NUMBER(10,0) | Número da transação de movimentação | OPERACIONAL | — |
| DATAMOVNUMEROSERIE | DATE | Data de movimentação | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Bloqueio | OPERACIONAL | — |
| AVARIA | VARCHAR2(1) | Avaria | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | ITEM DE NÚMERO DE SÉRIE CONFERIDO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
