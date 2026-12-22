# 📊 Tabela: PCMETAFORNEC

> **Descrição (Oracle):** Tabela de Metas por Fornecedor

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Indica a data de inclisão da meta. | CHAVE PRIMÁRIA (PK) | — |
| PERVENDAPREV | NUMBER(5,2) | Indica a previsão do percentual de venda. | OPERACIONAL | — |
| VLVENDAPREV | NUMBER(14,2) | Indica a previsão do valor de venda. | OPERACIONAL | — |
| VLVENDA | NUMBER(14,2) | Indica a previsão de venda | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Indica o valor do custo real. | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Indica o valor do custo financeiro. | OPERACIONAL | — |
| VLTABELA | NUMBER(14,2) | Indica o valor de tabela. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
