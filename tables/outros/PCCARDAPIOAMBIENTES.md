# 📊 Tabela: PCCARDAPIOAMBIENTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAMBIENTE | NUMBER(6,0) | Codigo Grupo | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descição do Grupo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cor do Grupo | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |

---
*Documentação gerada automaticamente.*
