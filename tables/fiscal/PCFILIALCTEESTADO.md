# 📊 Tabela: PCFILIALCTEESTADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCTE | NUMBER(10,0) | Código do CTE | CHAVE PRIMÁRIA (PK) | — |
| NUMCTE | NUMBER(10,0) | Próximo número CTE | OPERACIONAL | — |
| SERIECTE | VARCHAR2(3) | Série CTE | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| UF | VARCHAR2(2) | Estado da CTE | CHAVE ESTRANGEIRA (FK) | [PCESTADO](PCESTADO.md) |

---
*Documentação gerada automaticamente.*
