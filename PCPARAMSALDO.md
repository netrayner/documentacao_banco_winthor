# 📊 Tabela: PCPARAMSALDO

> **Descrição (Oracle):** Tabela das fórmulas que poderão ser utilizadas em diversos cálculos dentro do WinThor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DESCMAX | NUMBER(12,6) | Percentual do desconto máximo permitido, porém este campo somente é utilizado na fórmula de cálculo do saldo da conta corrente do RCA. | OPERACIONAL | — |
| QTMINITENS | NUMBER(4,0) | Quantidade mínima de itens que um pedido deverá ter, para que seja permitido informar desconto financeiro. | OPERACIONAL | — |
| FIXO | NUMBER(20,8) | Valor fixo utilizado na fórmula de cálculo do saldo da conta corrente do RCA. | OPERACIONAL | — |
| PERCMAXDESCFIN | NUMBER(12,6) | Percentual máximo de desconto financeiro que poderá ser informado no pedido de venda. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
