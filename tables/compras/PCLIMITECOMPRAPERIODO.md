# 📊 Tabela: PCLIMITECOMPRAPERIODO

> **Descrição (Oracle):** Tabela de Limite de compra por período e comprador

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAINICIAL | DATE | Data inicial do período do limite de compra por comprador. | OPERACIONAL | — |
| DATAFINAL | DATE | Data final do período do limite de compra por comprador. | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador para lançamento do valor de limite de compra por período. | OPERACIONAL | — |
| VALORLIMITE | NUMBER(18,6) | Valor limite do período de compra por comprador. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | GRAVAR O CODIGO DA FILIAL NO REGISTRO. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | GRAVAR O CODIGO DO FORNECEDOR NO REGISTRO. | OPERACIONAL | — |
| CODGRUPO | NUMBER(10,0) | Código do grupo de filiais | OPERACIONAL | — |
| LIMITEPORGRUPO | VARCHAR2(1) | Limite por gurpo de filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
