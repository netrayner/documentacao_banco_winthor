# 📊 Tabela: PCLIMITECOMPRADIA

> **Descrição (Oracle):** Tabela para armazenar valor do limite de compra diário por comprador.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data para lançamento do valor de limite de compra por comprador. | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador para lançamento do valor de limite de compra diário. | OPERACIONAL | — |
| VALORLIMITE | NUMBER(18,6) | Valor limite diário de compra por comprador. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
