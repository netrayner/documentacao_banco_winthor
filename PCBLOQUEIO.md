# 📊 Tabela: PCBLOQUEIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOTBLOQUEIO | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTMOTBLOQUEIO | DATE | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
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
