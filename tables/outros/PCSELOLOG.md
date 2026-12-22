# 📊 Tabela: PCSELOLOG

> **Descrição (Oracle):** Grava log de movimentações, com quantidades divergentes do pedido de venda.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido que está ocorrendo a divergência. | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código do produto que está sendo conferido e que possui divergência | OPERACIONAL | — |
| DATA | DATE | Data/Hora da gravação da Movimentação | OPERACIONAL | — |
| CODUSUR | NUMBER(6,0) | Usuário que efetuou a gravação com divergência | OPERACIONAL | — |
| QTEDIDOORIG | NUMBER(10,0) | Quantidade de selos que o produto deveria ter movimentado | OPERACIONAL | — |
| QTPEDIDOCONF | NUMBER(10,0) | Quantidade de selos que o usuário conferiu para o produto | OPERACIONAL | — |
| QTDIVERGENCIA | NUMBER(10,0) | Quantidade da divergência por produto e pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
