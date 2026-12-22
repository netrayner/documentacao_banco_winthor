# 📊 Tabela: PCPLANPAGAMENTOMARKETPLACE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador gerado automaticamente | CHAVE PRIMÁRIA (PK) | — |
| IDFILIALECOMMERCE | NUMBER(22,0) | Id da filial e-commerce (tabela pcfilialecommerce) | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](../vendas/PCFILIALECOMMERCE.md) |
| IDCIASHOPMARKETPLACE | NUMBER(22,0) | ID do marketplace(tabela PCCIASHOPMARKETPLACE) | CHAVE ESTRANGEIRA (FK) | [PCCIASHOPMARKETPLACE](PCCIASHOPMARKETPLACE.md) |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento (tabela PCPLPAG) | CHAVE ESTRANGEIRA (FK) | [PCPLPAG](../core/PCPLPAG.md) |

---
*Documentação gerada automaticamente.*
