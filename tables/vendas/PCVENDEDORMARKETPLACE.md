# 📊 Tabela: PCVENDEDORMARKETPLACE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador gerado automaticamente | CHAVE PRIMÁRIA (PK) | — |
| IDFILIALECOMMERCE | NUMBER(22,0) | Id da filial e-commerce (tabela pcfilialecommerce) | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| IDCIASHOPMARKETPLACE | NUMBER(22,0) | ID do marketplace(tabela PCCIASHOPMARKETPLACE) | CHAVE ESTRANGEIRA (FK) | [PCCIASHOPMARKETPLACE](../outros/PCCIASHOPMARKETPLACE.md) |
| CODUSUR | NUMBER(5,0) | Código do vendedor  Winthor (tabela PCUSUARI) | CHAVE ESTRANGEIRA (FK) | [PCUSUARI](../core/PCUSUARI.md) |

---
*Documentação gerada automaticamente.*
