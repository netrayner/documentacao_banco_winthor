# 📊 Tabela: PCLOGAUTORC

> **Descrição (Oracle):** Tabela de Log da tabela (PCAUTORC)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDIDO | NUMBER(10,0) | Nº Pedido | CHAVE PRIMÁRIA (PK) | — |
| TAXAFIN | NUMBER(8,4) | não utilizado | OPERACIONAL | — |
| DATA | DATE | Data inclusão | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código forma pagamento | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Condição da venda | OPERACIONAL | — |
| LIBERALIMCRED | VARCHAR2(1) | Liberar limite credito | OPERACIONAL | — |
| LIMCRED | NUMBER(12,2) | Limite do credito | OPERACIONAL | — |
| VLPENDENTE | NUMBER(12,2) | Valor Pendente | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODUSUR | NUMBER(6,0) | Código do usuário | OPERACIONAL | — |
| DTUTILIZACAO | DATE | Data utilização | OPERACIONAL | — |
| CODFUNCUTILIZACAO | NUMBER(8,0) | Código do funcionário que utilizou | OPERACIONAL | — |
| VLLIBERADO | NUMBER(18,6) | Valor liberado | OPERACIONAL | — |
| NUMPEDUTILIZACAO | NUMBER(10,0) | Número do pedido utilizado | OPERACIONAL | — |
| LIBERARPORPEDIDO | VARCHAR2(2) | Liberar por pedido | OPERACIONAL | — |
| NUMPEDLIBERAR | NUMBER(10,0) | Número do pedido a liberar | OPERACIONAL | — |
| CODPLPAGLIBERADO | NUMBER(4,0) | Código forma pagamento liberado | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Observação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
