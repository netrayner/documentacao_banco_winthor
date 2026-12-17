# 📊 Tabela: PCBONUSIMPC

> **Descrição (Oracle):** Cabeçalho de Bonus importado

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(6,0) | Numero do Bonus | CHAVE PRIMÁRIA (PK) | — |
| QTPEDIDO | NUMBER(6,0) | Quantidade do pedido | OPERACIONAL | — |
| VALORTOTAL | NUMBER(14,2) | Valor Total do Bonus | OPERACIONAL | — |
| PESOTOTAL | NUMBER(14,2) | Peso Total do Bonus | OPERACIONAL | — |
| CODFUNCBONUS | NUMBER(8,0) | Funcionario que Fez o Bonus | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial | OPERACIONAL | — |
| DTMONTAGEM | DATE | Data da Montagem | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(40) | Observação do bonus | OPERACIONAL | — |
| EMITIDO | VARCHAR2(1) | Se foi emitido ou não | OPERACIONAL | — |
| DTCANCEL | DATE | Data do Cancelamento do Bonus | OPERACIONAL | — |
| DTFECHA | DATE | Data do Fechamento do Bonus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
