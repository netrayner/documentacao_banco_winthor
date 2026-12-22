# 📊 Tabela: PCFATURASLOC

> **Descrição (Oracle):** Tabela de faturas do contrato de locação .

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | CHAVE PRIMÁRIA (PK) | [PCCONTRATOCOMODLOC](../outros/PCCONTRATOCOMODLOC.md) |
| DTINICIO | DATE | Indica a data de inicio período de locação. | CHAVE PRIMÁRIA (PK) | — |
| DTFINAL | DATE | Indica a data final do período de locação. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número transação de venda. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
