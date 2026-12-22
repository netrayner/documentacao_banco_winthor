# 📊 Tabela: PCLOGPROCESSAMENTOCTE

> **Descrição (Oracle):** Tabela de log processamento CTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número da Transação do CT. | CHAVE PRIMÁRIA (PK) | — |
| LOG | CLOB | Situação atual. | OPERACIONAL | — |
| DTAHORAGERACAO | DATE | Data e hora de geração. | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Ordem a ser apresentado. | CHAVE PRIMÁRIA (PK) | — |
| MOVIMENTO | VARCHAR2(1) | Tipo de movimentação (E = Entrada/ S = Saida) | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
