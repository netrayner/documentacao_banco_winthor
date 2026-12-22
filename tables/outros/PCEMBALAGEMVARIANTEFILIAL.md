# 📊 Tabela: PCEMBALAGEMVARIANTEFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Registro identificador | CHAVE PRIMÁRIA (PK) | — |
| VARIANTEID | NUMBER(10,0) | Identificador da variante | CHAVE ESTRANGEIRA (FK) | [PCEMBALAGEMECOMMERCEVARIANTE](../vendas/PCEMBALAGEMECOMMERCEVARIANTE.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODIGOECOMMERCE | NUMBER(10,0) | Código do ecommerce | OPERACIONAL | — |
| DATAULTIMAATUALIZACAO | DATE | Data a última atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
