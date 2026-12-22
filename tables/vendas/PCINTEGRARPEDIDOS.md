# 📊 Tabela: PCINTEGRARPEDIDOS

> **Descrição (Oracle):** Tabela grava status da integração de pedidos

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INTEGRADORA | NUMBER(6,0) | O código da integração. | OPERACIONAL | — |
| STATUSINTEGRACAO | VARCHAR2(30) | O status do pedido | OPERACIONAL | — |
| CODREFERENCIA | VARCHAR2(10) | O código da referência. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
