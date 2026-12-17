# 📊 Tabela: PCMOVETAPA

> **Descrição (Oracle):** Tabela de movimentação de etapa de produção.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(8,0) | Número da Ordem de Produção. | CHAVE PRIMÁRIA (PK) | — |
| OBS | VARCHAR2(200) | Observação da movimentada da etapa. | OPERACIONAL | — |
| CODETAPA | NUMBER(6,0) | Código da etapa utilizada na produção. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial da produção. | CHAVE PRIMÁRIA (PK) | — |
| DTINICIO | DATE | Data Inicio da Movimentação. | OPERACIONAL | — |
| DTFIM | DATE | Data Final da movimentação. | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação da Etapa na movimentação. | OPERACIONAL | — |
| DTCANCEL | DATE | Data do Cancelamento da Movimentação. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Funcionario que realizou o cancelamento. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Funcionario que lancou a movimetação. | OPERACIONAL | — |
| DTPREVISAOINICIO | DATE | Data e Hora em que a etapa será iniciada. | OPERACIONAL | — |
| DTPREVISAOFINAL | DATE | Data e Hora em que a etapa será finalizada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
