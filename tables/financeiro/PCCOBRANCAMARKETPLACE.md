# 📊 Tabela: PCCOBRANCAMARKETPLACE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador gerado automaticamente | CHAVE PRIMÁRIA (PK) | — |
| IDFILIALECOMMERCE | NUMBER(22,0) | Id da filial e-commerce (tabela pcfilialecommerce) | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](../vendas/PCFILIALECOMMERCE.md) |
| IDCIASHOPMARKETPLACE | NUMBER(22,0) | ID do marketplace(tabela PCCIASHOPMARKETPLACE) | CHAVE ESTRANGEIRA (FK) | [PCCIASHOPMARKETPLACE](../outros/PCCIASHOPMARKETPLACE.md) |
| CODCOBWINTHOR | VARCHAR2(4) | Código da cobrança winthor (tabela PCCOB) | CHAVE ESTRANGEIRA (FK) | [PCCOB](../core/PCCOB.md) |

---
*Documentação gerada automaticamente.*
