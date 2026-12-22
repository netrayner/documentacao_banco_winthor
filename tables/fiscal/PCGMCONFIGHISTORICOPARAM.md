# 📊 Tabela: PCGMCONFIGHISTORICOPARAM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequêncial da configuração do historico da parametrização | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | código da parametrização que ira utilizar os dados histórivos | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](../vendas/PCGMPARAMMETA.md) |
| CODTIPOMETA | NUMBER(10,0) | código do tipo de meta referente a combinação | OPERACIONAL | — |
| CODINDICADOR | NUMBER(10,0) | Código do indicador referente a combinação | OPERACIONAL | — |
| CODENTIDADEMETA | NUMBER(10,0) | Código da meta do colaborador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
