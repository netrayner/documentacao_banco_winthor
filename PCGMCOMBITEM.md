# 📊 Tabela: PCGMCOMBITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da combinação da meta | CHAVE PRIMÁRIA (PK) | [PCGMCOMBINACAO](PCGMCOMBINACAO.md) |
| FILTRO | VARCHAR2(7) | Sigla do tipo de filtro da combinação | CHAVE PRIMÁRIA (PK) | — |
| ITEM | VARCHAR2(50) | Item da combinação, entidade do filtro | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
