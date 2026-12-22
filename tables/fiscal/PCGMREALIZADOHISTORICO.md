# 📊 Tabela: PCGMREALIZADOHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinacao da parametrização atual | CHAVE PRIMÁRIA (PK) | [PCGMCOMBINACAO](../outros/PCGMCOMBINACAO.md) |
| CODPARAMMETA | NUMBER(10,0) | Código da parametrização atual | OPERACIONAL | — |
| CODTIPOMETA | NUMBER(10,0) | Código do tipo de meta | OPERACIONAL | — |
| CODINDICADOR | NUMBER(10,0) | Código do indicador | OPERACIONAL | — |
| ITEM | VARCHAR2(50) | Código do item da meta | OPERACIONAL | — |
| DATA | DATE | Data da meta histórica | CHAVE PRIMÁRIA (PK) | — |
| CODMETA | NUMBER(10,0) | Código da meta atual | CHAVE PRIMÁRIA (PK) | [PCGMMETA](../vendas/PCGMMETA.md) |
| REALIZADO | NUMBER(15,2) | Valor realizado da meta histórica | OPERACIONAL | — |
| FILTRO | VARCHAR2(7) | Filtro do tipo de meta | OPERACIONAL | — |
| VLPROJECAO | NUMBER(15,2) | Valor projetado para o mês de dezembro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
