# 📊 Tabela: PCCATEGORIAFILIALECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODIGOECOMMERCE | NUMBER(10,0) | Código ecommerce | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial withor | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CATEGORIAID | NUMBER(10,0) | Identificador da categoria | OPERACIONAL | — |
| DATAULTIMAATUALIZACAO | DATE | Data a última atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
