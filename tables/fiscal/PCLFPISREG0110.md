# 📊 Tabela: PCLFPISREG0110

> **Descrição (Oracle):** Tabela de log processamento NFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| DATAINI | DATE | Data Inicial do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| DATAFIM | DATE | Data Final do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| CODINCTRIB | NUMBER(1,0) | Código indicador da incidência tributária no período. | OPERACIONAL | — |
| CODTIPOCONT | NUMBER(1,0) | Código indicador do Tipo de Contribuição Apurada. | OPERACIONAL | — |
| INDAPROCRED | NUMBER(1,0) | Código indicador de método de apropriação de créditos comuns. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
