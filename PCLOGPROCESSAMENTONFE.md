# 📊 Tabela: PCLOGPROCESSAMENTONFE

> **Descrição (Oracle):** Tabela de log processamento MDFe

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação da MDFe. | CHAVE PRIMÁRIA (PK) | — |
| MOVIMENTO | VARCHAR2(1) | Movimento: [S] Saída [E] Entrada. | CHAVE PRIMÁRIA (PK) | — |
| LOG | CLOB | Situação atual. | OPERACIONAL | — |
| DTAHORAGERACAO | DATE | data e hora de geração. | OPERACIONAL | — |
| ORDEM | NUMBER(6,0) | Ordem a ser apresentado. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
