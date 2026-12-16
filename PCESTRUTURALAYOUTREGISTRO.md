# 📊 Tabela: PCESTRUTURALAYOUTREGISTRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do layout | CHAVE PRIMÁRIA (PK) | — |
| CODIGO_ESTRUTURA | NUMBER(10,0) | Código da estrutura | CHAVE ESTRANGEIRA (FK) | [PCESTRUTURALAYOUT](PCESTRUTURALAYOUT.md) |
| NOME | VARCHAR2(32) | Nome da estrutura | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem da estrutura | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
