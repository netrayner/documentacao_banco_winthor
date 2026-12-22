# 📊 Tabela: PCTRIBUTACAOCIASHOP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | ID da registro | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODPRACA | NUMBER(22,0) | Código da praça | CHAVE ESTRANGEIRA (FK) | [PCPRACA](../core/PCPRACA.md) |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
