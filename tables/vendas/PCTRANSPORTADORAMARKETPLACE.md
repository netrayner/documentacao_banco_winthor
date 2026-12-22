# 📊 Tabela: PCTRANSPORTADORAMARKETPLACE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador gerado automaticamente | CHAVE PRIMÁRIA (PK) | — |
| IDFILIALECOMMERCE | NUMBER(22,0) | Id da filial e-commerce (tabela pcfilialecommerce) | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| IDCIASHOPMARKETPLACE | NUMBER(22,0) | ID do marketplace(tabela PCCIASHOPMARKETPLACE) | CHAVE ESTRANGEIRA (FK) | [PCCIASHOPMARKETPLACE](../outros/PCCIASHOPMARKETPLACE.md) |
| CODTRANSPORTADORA | NUMBER(6,0) | Código da transportadora Winthor (tabela PCFORNEC) | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |

---
*Documentação gerada automaticamente.*
