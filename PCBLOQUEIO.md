# 📊 Tabela: PCBLOQUEIO

> **Descrição (Oracle):** Tabela define quais usuários tem acesso a liberar pedidos conforme o bloqueio comercial.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOTBLOQUEIO | NUMBER(8,0) | Código do bloqueio | CHAVE PRIMÁRIA (PK) | — |
| DTMOTBLOQUEIO | DATE | Data do bloqueio | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Condição de venda | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da praça | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Indica o código do motivo do bloqueio do pedido de venda. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Indica o código da cobrança de venda. | OPERACIONAL | — |
| CLIENTEMONITORADO | VARCHAR2(1) | Indica o cliente monitorado. | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Indica a origem pedido. | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Indica bloque por tipo de frete. | OPERACIONAL | — |
| MATRICULAEMPR | NUMBER(8,0) | Código do funcionário emitente do pedido | OPERACIONAL | — |
| VLMAXPEDIDO | NUMBER(18,6) | Campo para restringir valor maximo de pedidos. | OPERACIONAL | — |
| VLMAXPED | NUMBER(18,6) | Valor Maximo para pedidos de venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
