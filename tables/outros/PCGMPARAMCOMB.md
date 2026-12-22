# 📊 Tabela: PCGMPARAMCOMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da combinação | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | Código da parametrização da meta | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](../vendas/PCGMPARAMMETA.md) |
| CODINDICADOR | NUMBER(10,0) | Código do indicador | CHAVE ESTRANGEIRA (FK) | [PCGMINDICADOR](PCGMINDICADOR.md) |
| CODTIPOMETA | NUMBER(10,0) | Código do tipo de meta | CHAVE ESTRANGEIRA (FK) | [PCGMTIPOMETA](../vendas/PCGMTIPOMETA.md) |

---
*Documentação gerada automaticamente.*
