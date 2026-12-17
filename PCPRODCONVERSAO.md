# 📊 Tabela: PCPRODCONVERSAO

> **Descrição (Oracle):** Tabela para gravar log de conversão

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Cód. Filial | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Cód. De operação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Cód. Do produto | OPERACIONAL | — |
| QT | NUMBER(20,6) | Qt. A ser convertida | OPERACIONAL | — |
| MATRICULA | NUMBER(6,0) | Matrícula funcionário | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(40) | Rotina de lançamento | OPERACIONAL | — |
| DATA | DATE | Data do lançamento | OPERACIONAL | — |
| MAQUINA | VARCHAR2(20) | Maquina que originou lançamento | OPERACIONAL | — |
| USUARIO | VARCHAR2(40) | Usuário que fez o lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
