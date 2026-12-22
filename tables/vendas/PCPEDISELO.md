# 📊 Tabela: PCPEDISELO

> **Descrição (Oracle):** Tabela para armazenar a movimentação dos selos por pedido de venda

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGUIA | VARCHAR2(14) | Número da guia referente a movimentação | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de venda que utiliza a guia do selo | OPERACIONAL | — |
| QTSAIDA | NUMBER(10,0) | Qtd. De selos utilizados na movimentação | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Cód. Produto que utilizou a guia de selo | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Nº. De sequencia da digitação do item do pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
