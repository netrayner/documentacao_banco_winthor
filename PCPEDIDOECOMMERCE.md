# 📊 Tabela: PCPEDIDOECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| NUMEROPEDIDOECOMMERCE | NUMBER(10,0) | Número de pedido ecommerce | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| ORIGEMPEDIDO | VARCHAR2(500) | Origem do pedido | OPERACIONAL | — |
| PEDIDOJSON | CLOB | Pedido em JSON | OPERACIONAL | — |
| ULTIMAATUALIZACAO | DATE | Data da última atualização | OPERACIONAL | — |
| STATUS | VARCHAR2(50) | Status do pedido | OPERACIONAL | — |
| DATACANCELAMENTO | DATE | Data de cancelamento | OPERACIONAL | — |
| NUMEROPEDIDOMARKTPLACE | VARCHAR2(150) | Número de pedido do marketplace | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
