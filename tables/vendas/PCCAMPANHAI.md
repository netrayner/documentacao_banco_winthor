# 📊 Tabela: PCCAMPANHAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCAMPANHA | NUMBER(10,0) | Indica o código da campanha de venda. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto pertencente à campanha de vendas. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor do produto. | OPERACIONAL | — |
| OBRIGATORIO | VARCHAR2(1) | Indica se este produto será ou não obrigatório a venda para considerar como cliente positivado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
