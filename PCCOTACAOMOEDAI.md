# 📊 Tabela: PCCOTACAOMOEDAI

> **Descrição (Oracle):** Tabela de Cotações de Moedas Estrangeiras.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATACOTACAO | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| COTACAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| COTACAOCOMPRA | NUMBER(12,6) | Valor da Cotação Livre (Compra) da moeda. | OPERACIONAL | — |
| COTACAOVENDA | NUMBER(12,6) | Valor da Cotação Livre (Venda) da moeda. | OPERACIONAL | — |
| TIPOPARIDADE | VARCHAR2(1) | Tipo de paridade | OPERACIONAL | — |
| PARIDADECOMPRA | NUMBER(12,6) | Paridade em relação ao dolar de compra | OPERACIONAL | — |
| PARIDADEVENDA | NUMBER(12,6) | Paridade em relação ao dolar de venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
