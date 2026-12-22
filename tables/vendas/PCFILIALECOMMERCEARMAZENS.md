# 📊 Tabela: PCFILIALECOMMERCEARMAZENS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | identificador incremental | CHAVE PRIMÁRIA (PK) | — |
| ID_ARMAZEM | NUMBER(22,0) | id do armazem | CHAVE ESTRANGEIRA (FK) | [PCARMAZEMECOMMERCE](PCARMAZEMECOMMERCE.md) |
| ID_FILIAL_ECOMMERCE | NUMBER(10,0) | id da fililal e-commerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| ATIVO | NUMBER(1,0) | indica se esta ativo ou nao | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
