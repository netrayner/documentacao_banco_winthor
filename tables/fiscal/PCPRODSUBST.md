# 📊 Tabela: PCPRODSUBST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODSUBST | NUMBER(6,0) | Indica o código do produto substituído. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(6,0) | Indica o sequencial do produto substituído. | CHAVE PRIMÁRIA (PK) | — |
| CODPRODSIMIL | NUMBER(6,0) | Indica o código do produto similar. | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDSUBST | NUMBER(10,0) | Indica o número do pedido com produto substituído. | CHAVE PRIMÁRIA (PK) | — |
| DATASUBST | DATE | Indica a data da substituição. | OPERACIONAL | — |
| CODFUNCSUBST | NUMBER(8,0) | Indica o código do funcionário da substituição. | OPERACIONAL | — |
| PTABELASUBST | NUMBER(18,6) | Indica o preço de tabela produto substituído. | OPERACIONAL | — |
| PTABELASIMILAR | NUMBER(18,6) | Indica o preço de tabela do produto similar. | OPERACIONAL | — |
| QTSUBST | NUMBER(14,6) | Quantidade da substituição. | OPERACIONAL | — |
| QTSIMILAR | NUMBER(14,6) | Quantidade do similar. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
