# 📊 Tabela: PCMOVSELO

> **Descrição (Oracle):** Armazenar movimentação de selos por Notas Fiscais, alimentada na venda balcão ou no Faturamento.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGUIA | VARCHAR2(14) | CODGUIA | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(10,0) | NUMTRANSITEM | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | NUMTRANSVENDA | OPERACIONAL | — |
| QTSAIDA | NUMBER(10,0) | QTSAIDA | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | NUMTRANSENT | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
