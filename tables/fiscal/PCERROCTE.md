# 📊 Tabela: PCERROCTE

> **Descrição (Oracle):** Tabela de erro CTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número da Transação. | CHAVE PRIMÁRIA (PK) | — |
| CODMENSAGEM | NUMBER(10,0) | Código Principal do Erro. | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR1 | NUMBER(10,0) | Indica o processo com erro 1. | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR2 | NUMBER(10,0) | Indica o processo com erro 2. | OPERACIONAL | — |
| CODAUXILIAR3 | NUMBER(10,0) | Indica o processo com erro 3. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
