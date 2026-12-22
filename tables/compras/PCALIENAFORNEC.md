# 📊 Tabela: PCALIENAFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CATEGORIA | NUMBER(6,0) | Código da categoria: ramo atividade, praça, produto, etc. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| REFWINTHOR | VARCHAR2(40) | Código do Whinthor: ramo atividade, praça, produto,etc. | CHAVE PRIMÁRIA (PK) | — |
| ALIENACAO | VARCHAR2(40) | Código de alienação com o fornecedor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
