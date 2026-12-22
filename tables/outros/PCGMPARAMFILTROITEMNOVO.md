# 📊 Tabela: PCGMPARAMFILTROITEMNOVO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ITEM | VARCHAR2(50) | Item novo | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(10,0) | Código da combinação da parametrização da meta | CHAVE PRIMÁRIA (PK) | [PCGMPARAMFILTRO](PCGMPARAMFILTRO.md) |
| FILTRO | VARCHAR2(7) | Sigla do filtro da parametrização | CHAVE PRIMÁRIA (PK) | [PCGMPARAMFILTRO](PCGMPARAMFILTRO.md) |
| GEROUMETA | VARCHAR2(1) | Se gerou meta ou não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
